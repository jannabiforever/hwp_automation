"""HWP 애플리케이션 파사드.

- EnsureDispatch로 early-binding 바인딩 (정적 타입 ↔ 런타임 클래스 일치).
- 단일 인스턴스 재사용(싱글톤): HWP는 attach(GetActiveObject)가 안 되고
  콜드 스타트가 비싸므로(~2.3초), 한 번 띄운 프로세스를 재사용한다.
- 결정적 정리: close()/컨텍스트 매니저가 주 경로, __del__은 안전망.
  Quit() 후에도 Hwp.exe가 잔존하므로, '우리가 띄운' PID만 골라 강제 종료한다.
- COM 경계의 com_error 는 HwpComError 로 변환해 사용자에게 노출한다.
"""

from __future__ import annotations

import contextlib
import functools
import subprocess
from typing import TYPE_CHECKING, ClassVar, cast

import pythoncom
from win32com.client import gencache

from ..enums import FieldNumber, FieldOption, FileFormat, MoveId, TextFormat
from ..errors import HwpActionError, HwpComError, HwpScanError

if TYPE_CHECKING:
    from collections.abc import Callable
    from typing import Concatenate

    from .._com import HasHSet, HwpCom
    from ..actions import ParameterAction
    from ..actions.table import TableCreation
    from ..domain.table import Table

_PROG_ID = "HWPFrame.HwpObject"
_SECURITY_MODULE = ("FilePathCheckDLL", "FilePathCheckerModule")

# COM 예외 타입 (win32com 환경에 따라 pythoncom.com_error 로 노출).
_COM_ERROR: type[BaseException] = getattr(pythoncom, "com_error", Exception)

# --- 본문 스캔 내부 상수 (스캔 프리미티브는 비공개 표면 — get_selected_text 전용) ---
_SCAN_OPTION_DEFAULT = 0
_SCAN_RANGE_SELECTION = 0x00FF  # 실측: 셀렉션 범위 스캔 (프로브 2차 B)
_SCAN_MAX_CHUNKS = 10_000  # GetText 폭주 가드
_SCAN_STATE_TEXT = 2
_SCAN_STATE_NEXT_PARA = 3  # 실측(게이트 G5): "\r\n<다음 문단>" 페이로드 동반
_SCAN_STATES_END = frozenset({0, 1})


def _wrap_com[**P, R](
    fn: Callable[Concatenate[Hwp, P], R],
) -> Callable[Concatenate[Hwp, P], R]:
    """COM 호출의 ``com_error`` 를 ``HwpComError`` 로 변환한다."""

    @functools.wraps(fn)
    def inner(self: Hwp, *args: P.args, **kwargs: P.kwargs) -> R:
        try:
            return fn(self, *args, **kwargs)
        except _COM_ERROR as e:
            raise HwpComError.from_com(e) from e

    return inner


def _split_fields(raw: str) -> list[str]:
    """GetFieldList 반환 문자열(0x02 구분)을 리스트로 분리한다."""
    return raw.split("\x02") if raw else []


def _hwp_pids() -> set[int]:
    """현재 실행 중인 Hwp.exe PID 집합 (tasklist 기반)."""
    try:
        out = subprocess.run(
            ["tasklist", "/FI", "IMAGENAME eq Hwp.exe", "/FO", "CSV", "/NH"],
            capture_output=True,
            text=True,
            check=False,
        ).stdout
    except OSError:
        return set()
    pids: set[int] = set()
    for line in out.splitlines():
        cols = line.strip().strip('"').split('","')
        if len(cols) >= 2 and cols[0].lower().startswith("hwp"):
            try:
                pids.add(int(cols[1]))
            except ValueError:
                continue
    return pids


class Hwp:
    """HWP COM 객체의 타입 안전 파사드 (싱글톤)."""

    _instance: ClassVar[Hwp | None] = None

    def __new__(cls, *, visible: bool = False) -> Hwp:
        del visible  # __init__ 에서 사용
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, *, visible: bool = False) -> None:
        if getattr(self, "_initialized", False):
            return
        pythoncom.CoInitialize()
        before = _hwp_pids()
        self._raw: HwpCom = cast("HwpCom", gencache.EnsureDispatch(_PROG_ID))
        self._owned_pids: set[int] = _hwp_pids() - before
        self._raw.RegisterModule(*_SECURITY_MODULE)
        self._raw.XHwpWindows.Item(0).Visible = visible
        self._closed = False
        self._initialized = True

    def __enter__(self) -> Hwp:
        return self

    def __exit__(self, *exc: object) -> None:
        self.close()

    def close(self) -> None:
        """HWP를 종료하고 리소스를 정리한다 (멱등)."""
        if getattr(self, "_closed", True):
            return
        self._closed = True
        with contextlib.suppress(Exception):
            self._raw.Quit()
        self._terminate_owned()
        with contextlib.suppress(Exception):
            pythoncom.CoUninitialize()
        type(self)._instance = None
        self._initialized = False

    def __del__(self) -> None:
        with contextlib.suppress(Exception):
            self.close()

    def _terminate_owned(self) -> None:
        """Quit 후 잔존하는, 우리가 띄운 Hwp.exe만 강제 종료."""
        for pid in self._owned_pids:
            subprocess.run(
                ["taskkill", "/F", "/PID", str(pid)],
                capture_output=True,
                check=False,
            )
        self._owned_pids = set()

    # --- 액션 ---
    @_wrap_com
    def try_execute(self, action: ParameterAction) -> bool:
        """액션 빌더를 실행한다 (GetDefault → fill → Execute). False 도 정상 흐름.

        False 가 '정보'인 경우(프로브·기능 탐지) 전용. 일반 코드는 execute 를 쓸 것.
        """
        pset = cast("HasHSet", getattr(self._raw.HParameterSet, action.set_name))
        self._raw.HAction.GetDefault(action.action_id, pset.HSet)
        action.fill(pset)
        return self._raw.HAction.Execute(action.action_id, pset.HSet)

    def execute(self, action: ParameterAction) -> None:
        """액션 빌더를 실행한다. Execute 가 False 면 ``HwpActionError``."""
        if not self.try_execute(action):
            raise HwpActionError(action.action_id)

    @_wrap_com
    def run(self, action_id: str) -> None:
        """파라미터 없는 단순 액션을 실행한다 (예: ``MoveDocBegin``)."""
        self._raw.Run(action_id)

    # --- 파일 입출력 ---
    @_wrap_com
    def open(self, path: str, fmt: str = "", arg: str = "") -> bool:
        """문서를 연다. fmt 가 빈 문자열이면 자동 인식."""
        return self._raw.Open(path, fmt, arg)

    @_wrap_com
    def save(self, dirty_only: bool = True) -> bool:
        """현재 문서를 저장한다 (경로 미지정이면 대화상자)."""
        return self._raw.Save(dirty_only)

    @_wrap_com
    def save_as(self, path: str, fmt: str = FileFormat.HWP, arg: str = "") -> bool:
        """현재 문서를 지정 경로/포맷으로 저장한다."""
        return self._raw.SaveAs(path, fmt, arg)

    @_wrap_com
    def insert(self, path: str, fmt: str = "", arg: str = "") -> bool:
        """현재 캐럿 위치에 문서 파일을 끼워 넣는다."""
        return self._raw.Insert(path, fmt, arg)

    @_wrap_com
    def get_text(self, fmt: str = TextFormat.UNICODE) -> str:
        """문서 전체 텍스트 (UNICODE 기본 — TEXT는 win32com에서 인코딩 손실)."""
        return self._raw.GetTextFile(fmt, "")

    # --- 이동 ---
    @_wrap_com
    def move_pos(self, move_id: MoveId | int, para: int = 0, pos: int = 0) -> bool:
        """캐럿을 이동한다 (MoveId 또는 para/pos 좌표)."""
        return self._raw.MovePos(int(move_id), para, pos)

    @_wrap_com
    def get_pos(self) -> tuple[int, int, int]:
        """현재 캐럿 위치 ``(list, para, pos)`` 를 얻는다."""
        return self._raw.GetPos()

    @_wrap_com
    def set_pos(self, list_id: int, para: int, pos: int) -> bool:
        """캐럿을 ``(list, para, pos)`` 위치로 옮긴다."""
        return self._raw.SetPos(list_id, para, pos)

    # --- 필드(누름틀/데이터 필드) ---
    @_wrap_com
    def create_field(self, name: str, direction: str = "", memo: str = "") -> bool:
        """현재 위치에 누름틀 필드를 만든다."""
        return self._raw.CreateField(direction, memo, name)

    @_wrap_com
    def field_exist(self, field: str) -> bool:
        """지정한 필드가 문서에 존재하는지 검사한다."""
        return self._raw.FieldExist(field)

    @_wrap_com
    def move_to_field(
        self,
        field: str,
        *,
        text: bool = True,
        start: bool = True,
        select: bool = False,
    ) -> bool:
        """지정한 필드로 캐럿을 이동한다."""
        return self._raw.MoveToField(field, text, start, select)

    @_wrap_com
    def get_field_text(self, field: str) -> str:
        """지정한 필드의 텍스트를 얻는다."""
        return self._raw.GetFieldText(field)

    @_wrap_com
    def put_field_text(self, field: str, text: str) -> None:
        """지정한 필드의 내용을 채운다 (기존 내용은 지워짐)."""
        self._raw.PutFieldText(field, text)

    @_wrap_com
    def get_field_list(
        self,
        number: FieldNumber = FieldNumber.PLAIN,
        option: FieldOption = FieldOption.NONE,
    ) -> list[str]:
        """문서 중 필드 이름 리스트를 얻는다."""
        return _split_fields(self._raw.GetFieldList(int(number), int(option)))

    @_wrap_com
    def get_cur_field_name(self, option: FieldOption = FieldOption.NONE) -> str:
        """현재 캐럿 위치의 필드 이름을 얻는다 (없으면 빈 문자열)."""
        return self._raw.GetCurFieldName(int(option))

    # --- 표 셀 이동 ---
    @_wrap_com
    def move_to_cell(self, row: int, col: int, *, select: bool = False) -> bool:
        """캐럿이 속한 표의 (row, col) 셀로 이동한다 (0-based).

        캐럿이 표 밖이거나 좌표가 범위 밖이면 False — 캐럿은 움직이지 않는다
        (실측: 프로브 게이트 G3). 경계 검사를 겸한다.
        """
        return self._raw.MoveToCell(row, col, select)

    # --- 셀렉션 텍스트 (InitScan/GetText/ReleaseScan 을 한 곳에 봉인) ---
    @_wrap_com
    def get_selected_text(self) -> str:
        """현재 셀렉션의 텍스트를 얻는다 (문단 경계는 ``\\n``).

        InitScan(셀렉션 범위) → GetText 루프 → ReleaseScan 을 단일 호출에 봉인해
        스캔 상태 누수를 구조적으로 차단한다. 실측(게이트 G5): state 3(다음
        문단)의 청크가 ``\\r\\n`` 구분자를 이미 포함하므로 청크를 그대로 잇고
        마지막에 개행만 정규화한다. 실패 시 ``HwpScanError``.
        """
        if not self._raw.InitScan(
            _SCAN_OPTION_DEFAULT, _SCAN_RANGE_SELECTION, 0, 0, 0, 0
        ):
            raise HwpScanError("InitScan 실패")  # 스캔 미개시 — ReleaseScan 불필요
        parts: list[str] = []
        try:
            for _ in range(_SCAN_MAX_CHUNKS):
                state, chunk = self._raw.GetText()
                if state in _SCAN_STATES_END:
                    break
                if state in (_SCAN_STATE_TEXT, _SCAN_STATE_NEXT_PARA):
                    parts.append(chunk)
                else:  # 101/102/컨트롤 진입·탈출 등 — v1 미지원 영역
                    raise HwpScanError(f"GetText 오류 state={state}")
            else:
                raise HwpScanError("GetText 폭주 가드 초과")
        finally:
            self._raw.ReleaseScan()
        return "".join(parts).replace("\r\n", "\n")

    # --- 도메인 슈가 ---
    def insert_table(
        self, rows: int, cols: int, *, creation: TableCreation | None = None
    ) -> Table:
        """현재 캐럿 위치에 표를 만들고 Table 핸들을 돌려준다 (= Table.create).

        [사후: 캐럿은 새 표의 (0,0) 셀]
        """
        from ..domain.table import Table

        return Table.create(self, rows, cols, creation=creation)
