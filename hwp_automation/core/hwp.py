"""HWP 애플리케이션 파사드.

- EnsureDispatch로 early-binding 바인딩 (정적 타입 ↔ 런타임 클래스 일치).
- 단일 인스턴스 재사용(싱글톤): HWP는 attach(GetActiveObject)가 안 되고
  콜드 스타트가 비싸므로(~2.3초), 한 번 띄운 프로세스를 재사용한다.
- 결정적 정리: close()/컨텍스트 매니저가 주 경로, __del__은 안전망.
  Quit() 후에도 Hwp.exe가 잔존하므로, '우리가 띄운' PID만 골라 강제 종료한다.
"""

from __future__ import annotations

import contextlib
import subprocess
from typing import TYPE_CHECKING, ClassVar, cast

import pythoncom
from win32com.client import gencache

if TYPE_CHECKING:
    from .._com import HasHSet, HwpCom
    from ..actions import ParameterAction

_PROG_ID = "HWPFrame.HwpObject"
_SECURITY_MODULE = ("FilePathCheckDLL", "FilePathCheckerModule")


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

    # --- API ---
    def execute(self, action: ParameterAction) -> bool:
        """액션 빌더를 실행한다 (GetDefault → fill → Execute)."""
        pset = cast("HasHSet", getattr(self._raw.HParameterSet, action.set_name))
        self._raw.HAction.GetDefault(action.action_id, pset.HSet)
        action.fill(pset)
        return self._raw.HAction.Execute(action.action_id, pset.HSet)

    def get_text(self) -> str:
        """문서 전체 텍스트 (UNICODE 포맷 — TEXT는 win32com에서 인코딩 손실)."""
        return self._raw.GetTextFile("UNICODE", "")
