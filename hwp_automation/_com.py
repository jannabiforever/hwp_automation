"""COM 인터페이스의 타입 경계 (Protocol).

generated.py(makepy 산출물)는 strict에서 타입이 잡히지 않으므로(전부 Any/Unknown),
파사드가 실제로 사용하는 COM 표면만 Protocol로 정의해 타입 안전성을 확보한다.
런타임 객체는 win32com이 EnsureDispatch로 돌려주는 실제 COM 객체이며,
이 Protocol들은 그 구조적 부분집합(structural subset)이다.

다음 단계(생성기 전체 확장)에서 generated.pyi 자동 생성으로 대체될 예정.
"""

from __future__ import annotations

from typing import Protocol


class HasHSet(Protocol):
    """모든 H* 파라미터셋이 갖는 백킹 셋(IDHwpParameterSet) 핸들."""

    HSet: object


class HInsertTextSet(HasHSet, Protocol):
    """HParameterSet.HInsertText — 텍스트 삽입 파라미터셋."""

    Text: str


class ParameterSets(Protocol):
    """hwp.HParameterSet — 파라미터셋 레지스트리 (PoC: InsertText만 노출)."""

    HInsertText: HInsertTextSet


class HAction(Protocol):
    """hwp.HAction — 액션 실행 인터페이스."""

    def GetDefault(self, action_id: str, pset: object) -> object: ...
    def Execute(self, action_id: str, pset: object) -> bool: ...
    def Run(self, action_id: str) -> object: ...


class _Window(Protocol):
    Visible: bool


class _Windows(Protocol):
    def Item(self, index: int) -> _Window: ...


class HwpCom(Protocol):
    """HWPFrame.HwpObject(IHwpObject)의 사용 표면."""

    HAction: HAction
    HParameterSet: ParameterSets
    XHwpWindows: _Windows

    def RegisterModule(self, module_type: str, module_name: str) -> bool: ...
    def Quit(self) -> None: ...
    def GetTextFile(self, format: str, option: str) -> str: ...
