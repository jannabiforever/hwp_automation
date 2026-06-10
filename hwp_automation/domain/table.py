"""표/셀 도메인 객체 (v1).

모델: ``Table`` 은 '표 내부의 안정 좌표' anchor((0,0) 셀의 ``(list, 0, 0)``)를
쥔 핸들이다. ``MoveToCell`` 이 표 내 절대 주소이므로 ``SetPos(anchor)`` 가 표 안
아무 셀에나 명중하면 모든 좌표 연산이 성립한다 (실측: 프로브 2차).

캐럿 계약: 모든 공개 메서드는 진입 시 재앵커(``SetPos → MoveToCell``)하므로
호출 전 캐럿 위치에 무의존이고, 종료 캐럿 위치를 docstring 사후 조건으로
명시한다. 자동 캐럿 복원은 하지 않는다.

v1 지원 범위: 본문(루트 리스트) 직속 · 비중첩 · 병합 없는 표.
설계 경위·실측 근거는 design-analysis.md 부록 G 참조.
"""

from __future__ import annotations

import contextlib
from dataclasses import replace
from typing import TYPE_CHECKING, final

from ..actions.table import TableCreation, TableDeleteLine, TableInsertLine
from ..actions.text import InsertText
from ..errors import HwpError, HwpTableError

if TYPE_CHECKING:
    from collections.abc import Iterator, Sequence

    from ..actions.base import ParameterAction
    from ..core.hwp import Hwp

type CaretPos = tuple[int, int, int]
"""GetPos/SetPos 좌표 (list, para, pos)."""

_ROOT_LIST = 0  # 본문 루트 리스트 id (실측) — v1 은 본문 직속 표만 지원

# TableInsertLine.side / TableDeleteLine.type 매핑 — 전부 런타임 실측 확정
# (프로브 게이트 G2: 마커 텍스트 판독. tools/_probe_table_gates_result.json).
_SIDE_COL_LEFT = 0
_SIDE_COL_RIGHT = 1
_SIDE_ROW_ABOVE = 2
_SIDE_ROW_BELOW = 3
_DELETE_COL = 0
_DELETE_ROW = 1


@final
class Table:
    """문서 내 표 하나의 핸들.

    획득은 ``create()``/``at_caret()`` (또는 ``Hwp.insert_table``)로만 한다.
    같은 표에 핸들을 둘 만들면 shape 캐시가 어긋날 수 있다.
    """

    def __init__(
        self, hwp: Hwp, anchor: CaretPos, shape: tuple[int, int] | None
    ) -> None:
        """내부 전용 — ``create()``/``at_caret()`` 를 쓸 것."""
        self._hwp = hwp
        self._anchor = anchor
        self._shape = shape  # (rows, cols) 캐시. 진실의 원천은 MoveToCell.

    # --- 획득 ---
    @classmethod
    def create(
        cls,
        hwp: Hwp,
        rows: int,
        cols: int,
        *,
        creation: TableCreation | None = None,
    ) -> Table:
        """캐럿 위치에 rows x cols 표를 만든다.

        ``creation`` 으로 폭/높이 등 추가 옵션을 줄 수 있다 (rows/cols 는 인자가
        덮어씀). 캐럿이 이미 표 안이면 중첩 표 생성을 막는다 (v1 미지원).
        [사후: 캐럿 (0,0) 셀]
        """
        if rows < 1 or cols < 1:
            msg = f"rows/cols 는 1 이상이어야 함: ({rows}, {cols})"
            raise ValueError(msg)
        # 중첩 가드. 프로브 이동 전에 캐럿을 기억해 거부 경로에서 복원한다
        # (표 밖이면 MoveToCell 은 캐럿을 움직이지 않으므로 복원 불필요 — G3).
        saved = hwp.get_pos()
        if hwp.move_to_cell(0, 0):
            hwp.set_pos(*saved)
            raise HwpTableError("캐럿이 표 안 — 중첩 표 생성은 v1 미지원")
        builder = (
            replace(creation, rows=rows, cols=cols)
            if creation is not None
            else TableCreation(rows=rows, cols=cols)
        )
        hwp.execute(builder)
        # 생성 직후 캐럿은 (0,0) 셀 (실측) — 방어적으로 정규화 후 앵커 취득.
        if not hwp.move_to_cell(0, 0):
            raise HwpTableError("표 생성 후 (0,0) 셀 진입 실패")
        return cls(hwp, hwp.get_pos(), (rows, cols))  # 캐시 선적재 — 스캔 면제

    @classmethod
    def at_caret(cls, hwp: Hwp) -> Table:
        """캐럿이 들어 있는 표를 핸들로 붙잡는다. 표 밖이면 ``HwpTableError``.

        shape 는 lazy — 첫 접근 시 경계 스캔 O(rows+cols).
        주의: 중첩 표 안에서 부르면 어느 표가 잡히는지 미실측 (v1 계약 외).
        [사후: 캐럿 (0,0) 셀]
        """
        if not hwp.move_to_cell(0, 0):
            raise HwpTableError("캐럿이 표 안에 없음")
        return cls(hwp, hwp.get_pos(), None)

    # --- 크기 ---
    @property
    def shape(self) -> tuple[int, int]:
        """(rows, cols). 캐시 적중 시 COM 0회.

        콜드(at_caret 직후)면 경계 스캔 O(rows+cols) — 1회성. 이 핸들 밖에서
        표를 바꿨다면 미반영: ``refresh_shape()`` 를 쓸 것.
        [사후(스캔 시): 캐럿 (0,0) 셀]
        """
        if self._shape is None:
            self._shape = self._measure()
        return self._shape

    def refresh_shape(self) -> tuple[int, int]:
        """캐시를 버리고 재스캔한다. 외부 편집(raw run/사용자 UI) 후 호출.

        [사후: 캐럿 (0,0) 셀]
        """
        self._shape = self._measure()
        return self._shape

    # --- 셀 접근 (shape 캐시 적중 시 COM 0회 — 콜드면 1회 경계 스캔) ---
    def __getitem__(self, key: tuple[int, int]) -> Cell:
        """``table[r, c]`` → 셀 좌표 뷰. 음수 인덱스 지원.

        shape 기준 범위 검사 — 밖이면 ``IndexError``.
        """
        row, col = self._normalize(*key)
        return Cell(self, row, col)

    def cell(self, row: int, col: int) -> Cell:
        """``__getitem__`` 과 동일 (명시적 호출형)."""
        return self[row, col]

    def iter_rows(self) -> Iterator[tuple[Cell, ...]]:
        """행 단위 lazy 이터레이션 (호출 시점 shape 기준)."""
        rows, cols = self.shape
        for r in range(rows):
            yield tuple(Cell(self, r, c) for c in range(cols))

    def iter_cells(self) -> Iterator[Cell]:
        """행 우선(row-major) 셀 이터레이션."""
        for row in self.iter_rows():
            yield from row

    # --- 셀 연산 (Cell 은 이 메서드들의 좌표 커링 뷰) ---
    # 좌표는 전부 _normalize 경유: 음수 인덱스 지원 + 범위 밖은 IndexError
    # (음수 좌표의 MoveToCell 거동은 미실측 — COM 도달 전에 차단한다).
    def read_cell(self, row: int, col: int) -> str:
        """셀 텍스트 (다문단은 ``\\n`` 연결, 빈 셀은 ``""``).

        음수 인덱스 지원, 범위 밖이면 ``IndexError``.
        [사후: 캐럿 셀 안, 셀렉션 해제]
        """
        row, col = self._normalize(row, col)
        self._focus(row, col)
        self._hwp.run("TableCellBlock")
        try:
            return self._hwp.get_selected_text()
        finally:
            self._hwp.run("Cancel")  # 스캔이 실패해도 셀렉션 해제 보장

    def write_cell(self, row: int, col: int, value: str) -> None:
        """셀 내용을 통째로 교체한다 (지우기 → 삽입).

        개행 포함 값은 ``ValueError`` (실측 G5: InsertText 가 개행을 묵살해
        조용한 데이터 손실 — v1 은 단일 문단만). 음수 인덱스 지원, 범위 밖이면
        ``IndexError``.
        [사후: 캐럿 삽입 텍스트 끝, 셀렉션 해제]
        """
        _reject_multiline(value)
        row, col = self._normalize(row, col)
        self.clear_cell(row, col)
        if value:
            self._hwp.execute(InsertText(text=value))

    def clear_cell(self, row: int, col: int) -> None:
        """셀 내용을 비운다.

        실측 G1': 셀 블록+Delete 는 내용을 못 지운다 — 리스트 처음~끝 텍스트
        선택 → Delete 경로 고정 (다문단 셀·빈 셀 재실행 모두 무해 확인).
        음수 인덱스 지원, 범위 밖이면 ``IndexError``.
        [사후: 캐럿 빈 셀 안, 셀렉션 해제]
        """
        row, col = self._normalize(row, col)
        self._focus(row, col)
        self._hwp.run("MoveListBegin")
        self._hwp.run("MoveSelListEnd")
        self._hwp.run("Delete")

    def focus_cell(self, row: int, col: int) -> None:
        """캐럿을 셀로 옮긴다 (수동 후속 작업용).

        음수 인덱스 지원, 범위 밖이면 ``IndexError``. [사후: 캐럿 셀 안]
        """
        row, col = self._normalize(row, col)
        self._focus(row, col)

    def apply_at(self, row: int, col: int, action: ParameterAction) -> None:
        """셀에 캐럿을 둔 채 임의 액션을 실행한다 — 서식 등 v1 미모델 영역의
        탈출구 (예: ``CellBorderFill`` — 표 안 실행 실측 확인).

        주의: 구조 변경 액션(TableInsertLine 등)을 직접 넣으면 shape 캐시가
        어긋난다 — 구조는 insert_rows/delete_row 류를 쓸 것.
        음수 인덱스 지원, 범위 밖이면 ``IndexError``.
        [사후: 캐럿 셀 안 + 액션 자체 부수효과]
        """
        row, col = self._normalize(row, col)
        self._focus(row, col)
        self._hwp.execute(action)

    # --- 일괄 읽기/쓰기 ---
    def read_rows(self) -> list[list[str]]:
        """표 전체 텍스트 스냅샷 (행 우선). [사후: 캐럿 마지막 셀]"""
        return [[cell.text for cell in row] for row in self.iter_rows()]

    def write_rows(self, data: Sequence[Sequence[str]]) -> None:
        """(0,0)부터 행 우선으로 채운다.

        data 가 표보다 크면 셀 변이 시작 전에 ``ValueError`` (자동 확장 없음 —
        ``insert_rows`` 를 명시 호출할 것; shape 캐시가 콜드면 검증을 위한
        경계 스캔 1회는 발생). 작으면 부분 채움.
        [사후: 캐럿 마지막으로 쓴 셀]
        """
        rows, cols = self.shape
        if len(data) > rows:
            msg = f"행 초과: data {len(data)}행 > 표 {rows}행"
            raise ValueError(msg)
        for r, row in enumerate(data):
            if len(row) > cols:
                msg = f"열 초과: data[{r}] {len(row)}열 > 표 {cols}열"
                raise ValueError(msg)
            for value in row:
                _reject_multiline(value)
        for r, row in enumerate(data):
            for c, value in enumerate(row):
                self.write_cell(r, c, value)

    # --- 구조 변경 (성공 시 캐시 산술 갱신 + 재앵커) ---
    def insert_rows(self, at: int = -1, count: int = 1, *, after: bool = True) -> None:
        """at 행 기준 count 개 행을 삽입한다 (기본: 마지막 행 뒤 = append).

        [사후: 캐럿 (0,0) 셀]
        """
        if count < 1:
            msg = f"count 는 1 이상이어야 함: {count}"
            raise ValueError(msg)
        rows, cols = self.shape
        row, _ = self._normalize(at, 0)
        self._focus(row, 0)
        self._hwp.execute(
            TableInsertLine(
                side=_SIDE_ROW_BELOW if after else _SIDE_ROW_ABOVE, count=count
            )
        )
        self._reanchor()
        self._shape = (rows + count, cols)

    def insert_cols(self, at: int = -1, count: int = 1, *, after: bool = True) -> None:
        """at 열 기준 count 개 열을 삽입한다. [사후: 캐럿 (0,0) 셀]"""
        if count < 1:
            msg = f"count 는 1 이상이어야 함: {count}"
            raise ValueError(msg)
        rows, cols = self.shape
        _, col = self._normalize(0, at)
        self._focus(0, col)
        self._hwp.execute(
            TableInsertLine(
                side=_SIDE_COL_RIGHT if after else _SIDE_COL_LEFT, count=count
            )
        )
        self._reanchor()
        self._shape = (rows, cols + count)

    def delete_row(self, at: int) -> None:
        """at 행을 삭제한다. 마지막 남은 행이면 ``ValueError``
        (표 소멸 거동 미실측 — v1 금지). [사후: 캐럿 (0,0) 셀]
        """
        rows, cols = self.shape
        if rows < 2:
            raise ValueError("마지막 행은 삭제할 수 없음 (표 소멸 — v1 미지원)")
        row, _ = self._normalize(at, 0)
        self._focus(row, 0)
        self._hwp.execute(TableDeleteLine(type=_DELETE_ROW))
        self._reanchor()
        self._shape = (rows - 1, cols)

    def delete_col(self, at: int) -> None:
        """at 열을 삭제한다. 마지막 남은 열이면 ``ValueError``.
        [사후: 캐럿 (0,0) 셀]
        """
        rows, cols = self.shape
        if cols < 2:
            raise ValueError("마지막 열은 삭제할 수 없음 (표 소멸 — v1 미지원)")
        _, col = self._normalize(0, at)
        self._focus(0, col)
        self._hwp.execute(TableDeleteLine(type=_DELETE_COL))
        self._reanchor()
        self._shape = (rows, cols - 1)

    # --- 탈출 / 컨텍스트 매니저 ---
    def exit(self) -> None:
        """보장: 반환 시 캐럿이 이 표 안에 있지 않다.

        캐럿이 이 표 안이면 ``run("Close")`` 로 루트 탈출(실측) 후 검증 —
        루트가 아니면 ``HwpTableError`` (중첩/비본문 컨텍스트 v1 미지원).
        이미 루트·다른 표·표 아닌 서브리스트에 있으면 캐럿을 원위치에 둔다.
        핸들이 무효(표 소멸)면 보장이 자명하게 충족되므로 no-op.
        """
        pos = self._hwp.get_pos()
        if pos[0] == _ROOT_LIST:
            return  # 이미 밖 — 계약 충족
        if not self._hwp.move_to_cell(0, 0):
            return  # 표 아닌 서브리스트(머리말 등) — 캐럿 불이동(G3), 그대로 둠
        # '이 표' 판정: 양쪽에서 (0,0) 셀로 수렴시켜 list id 만 비교한다.
        # anchor 전체 튜플 비교는 (a) 같은 셀 내 MoveToCell 의 offset 보존 여부가
        # 미실측이고 (b) 외부 편집으로 0행/0열이 늘어나면 anchor 가 더 이상
        # (0,0) 셀이 아니게 되어(드리프트) 오판한다 — list id 는 양쪽 모두 면역.
        caret_cell00 = self._hwp.get_pos()[0]
        if not self._hwp.set_pos(*self._anchor) or not self._hwp.move_to_cell(0, 0):
            self._hwp.set_pos(*pos)  # 핸들 무효 — 이 표는 없으니 계약 자명 충족
            return
        if self._hwp.get_pos()[0] != caret_cell00:
            self._hwp.set_pos(*pos)  # 다른 표 — 원위치 복원 후 no-op
            return
        self._hwp.run("Close")
        if self._hwp.get_pos()[0] != _ROOT_LIST:
            raise HwpTableError("루트 복귀 실패 — 중첩/비본문 컨텍스트 v1 미지원")

    def __enter__(self) -> Table:
        return self

    def __exit__(self, exc_type: object, exc: object, tb: object) -> None:
        if exc_type is not None:
            # 원 예외 전파 중 — exit() 의 HwpError 는 억제 (원 예외 우선)
            with contextlib.suppress(HwpError):
                self.exit()
            return
        self.exit()

    # --- 내부 ---
    def _focus(self, row: int, col: int) -> None:
        """재앵커: ``SetPos(anchor) → MoveToCell(row, col)``.

        실측(게이트 G4): 죽은 anchor 에도 SetPos 가 True 를 주고 루트로
        떨어진다 — 그래서 2단의 MoveToCell False 가 무효 핸들을 잡는다.
        """
        if not self._hwp.set_pos(*self._anchor):
            raise HwpTableError("표 핸들 무효 — 표 삭제/문서 교체 의심")
        if not self._hwp.move_to_cell(row, col):
            raise HwpTableError(
                f"셀 ({row}, {col}) 진입 실패 — 표 삭제 또는 외부 변경 의심"
                " (refresh_shape() 검토)"
            )

    def _reanchor(self) -> None:
        """캐럿이 표 안일 때 (0,0) 셀 기준으로 anchor 를 재취득한다."""
        if not self._hwp.move_to_cell(0, 0):
            raise HwpTableError("재앵커 실패 — 구조 변경 후 캐럿이 표 밖")
        self._anchor = self._hwp.get_pos()

    def _measure(self) -> tuple[int, int]:
        """MoveToCell 경계 스캔으로 (rows, cols) 측정 (실측 알고리즘).

        끝에서 anchor 도 재취득한다 — 외부 편집으로 0행/0열이 늘어나 anchor 가
        (0,0) 셀에서 밀려난 경우(드리프트)를 refresh_shape() 가 함께 치유.
        """
        self._focus(0, 0)
        rows = 1
        while self._hwp.move_to_cell(rows, 0):
            rows += 1
        cols = 1
        while self._hwp.move_to_cell(0, cols):
            cols += 1
        self._reanchor()
        return (rows, cols)

    def _normalize(self, row: int, col: int) -> tuple[int, int]:
        """음수 인덱스 해소 + shape 범위 검사 (밖이면 ``IndexError``)."""
        rows, cols = self.shape
        r = row + rows if row < 0 else row
        c = col + cols if col < 0 else col
        if not (0 <= r < rows and 0 <= c < cols):
            msg = f"셀 좌표 ({row}, {col}) 가 표 {rows}x{cols} 범위 밖"
            raise IndexError(msg)
        return (r, c)


def _reject_multiline(value: str) -> None:
    """다문단 쓰기 거부 — InsertText 는 개행을 묵살한다 (실측 G5: 'a\\nb'→'ab')."""
    if "\n" in value or "\r" in value:
        msg = "셀 쓰기는 단일 문단만 지원 (개행 포함 — v1 제한)"
        raise ValueError(msg)


@final
class Cell:
    """표의 (row, col) 좌표 뷰 — live 핸들이 아니다 (생성 시 COM 0회).

    좌표 의미론: 구조 변경 후 같은 Cell 은 '현재 그 좌표에 있는 셀'을 가리킨다
    (리스트 인덱스와 동일). 축소로 범위 밖이 되면 다음 사용에서
    ``HwpTableError``. 좌표는 읽기 전용이며, 모든 연산은 ``Table`` 의
    셀 메서드(read_cell/write_cell/...)에 위임한다.

    (frozen dataclass 가 아닌 이유: frozen 의 ``__setattr__`` 가 ``text``
    프로퍼티 setter 까지 차단한다 — ``__slots__`` + 읽기 전용 프로퍼티로 동등한
    불변성을 얻는다.)
    """

    __slots__ = ("_col", "_row", "_table")

    def __init__(self, table: Table, row: int, col: int) -> None:
        self._table = table
        self._row = row
        self._col = col

    def __repr__(self) -> str:
        return f"Cell({self._row}, {self._col})"

    @property
    def table(self) -> Table:
        """소속 표 핸들."""
        return self._table

    @property
    def row(self) -> int:
        """행 좌표 (0-based, 발급 시점에 정규화됨)."""
        return self._row

    @property
    def col(self) -> int:
        """열 좌표 (0-based, 발급 시점에 정규화됨)."""
        return self._col

    @property
    def text(self) -> str:
        """셀 텍스트 — ``Table.read_cell`` 위임."""
        return self._table.read_cell(self._row, self._col)

    @text.setter
    def text(self, value: str) -> None:
        """셀 내용 교체 — ``Table.write_cell`` 위임 (개행 포함 시 ValueError)."""
        self._table.write_cell(self._row, self._col, value)

    def clear(self) -> None:
        """셀 내용을 비운다 — ``Table.clear_cell`` 위임."""
        self._table.clear_cell(self._row, self._col)

    def focus(self) -> None:
        """캐럿을 이 셀로 옮긴다 — ``Table.focus_cell`` 위임."""
        self._table.focus_cell(self._row, self._col)

    def apply(self, action: ParameterAction) -> None:
        """셀에 캐럿을 둔 채 임의 액션 실행 — ``Table.apply_at`` 위임."""
        self._table.apply_at(self._row, self._col, action)
