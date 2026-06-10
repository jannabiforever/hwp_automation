"""기타 액션 (1)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar, Protocol, cast

from .._com import HasHSet
from .base import ParameterAction


class HActionCmdStatusSet(HasHSet, Protocol):
    """HParameterSet.HActionCmdStatus 의 셋 Protocol."""

    ActionCmdChecked: int
    ActionCmdEnabled: int
    ActionCmdRadio: int
    ActionCmdText: str


@dataclass
class ActionCmdStatus(ParameterAction):
    """액션 명령의 체크/활성/라디오 상태와 텍스트를 설정한다."""

    action_id: ClassVar[str] = (
        "ActionCmdStatus"  # TODO: 미검증 — 공식 문서에 없음, CreateAction 프로브 필요
    )
    set_name: ClassVar[str] = "HActionCmdStatus"
    action_cmd_checked: int | None = None
    action_cmd_enabled: int | None = None
    action_cmd_radio: int | None = None
    action_cmd_text: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HActionCmdStatusSet", pset)
        if self.action_cmd_checked is not None:
            s.ActionCmdChecked = self.action_cmd_checked
        if self.action_cmd_enabled is not None:
            s.ActionCmdEnabled = self.action_cmd_enabled
        if self.action_cmd_radio is not None:
            s.ActionCmdRadio = self.action_cmd_radio
        if self.action_cmd_text is not None:
            s.ActionCmdText = self.action_cmd_text


class HActionCrossRefSet(HasHSet, Protocol):
    """HParameterSet.HActionCrossRef 의 셋 Protocol."""

    Command: str


@dataclass
class ActionCrossRef(ParameterAction):
    """상호 참조 액션의 명령 문자열을 설정한다.

    동일 셋을 쓰는 다른 액션: ModifyCrossReference
    """

    action_id: ClassVar[str] = (
        "InsertCrossReference"  # 공식 문서 확인 (ActionObject.pdf)
    )
    set_name: ClassVar[str] = "HActionCrossRef"
    command: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HActionCrossRefSet", pset)
        if self.command is not None:
            s.Command = self.command


class HAutoFillSet(HasHSet, Protocol):
    """HParameterSet.HAutoFill 의 셋 Protocol."""

    AutoFillItem: int
    AutoFillSection: int


@dataclass
class AutoFill(ParameterAction):
    """자동 채우기 항목과 구간을 설정한다."""

    action_id: ClassVar[str] = (
        "AutoFill"  # TODO: 미검증 — 공식 문서에 없음, CreateAction 프로브 필요
    )
    set_name: ClassVar[str] = "HAutoFill"
    auto_fill_item: int | None = None
    auto_fill_section: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HAutoFillSet", pset)
        if self.auto_fill_item is not None:
            s.AutoFillItem = self.auto_fill_item
        if self.auto_fill_section is not None:
            s.AutoFillSection = self.auto_fill_section


class HAutoNumSet(HasHSet, Protocol):
    """HParameterSet.HAutoNum 의 셋 Protocol."""

    NewNumber: int
    NumFormat: int
    NumType: int


@dataclass
class AutoNum(ParameterAction):
    """자동 번호의 시작 값과 번호 형식/종류를 설정한다.

    동일 셋을 쓰는 다른 액션: NewNumberModify
    """

    action_id: ClassVar[str] = "NewNumber"  # 공식 문서 확인 (ActionObject.pdf)
    set_name: ClassVar[str] = "HAutoNum"
    new_number: int | None = None
    num_format: int | None = None
    num_type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HAutoNumSet", pset)
        if self.new_number is not None:
            s.NewNumber = self.new_number
        if self.num_format is not None:
            s.NumFormat = self.num_format
        if self.num_type is not None:
            s.NumType = self.num_type


class HChComposeSet(HasHSet, Protocol):
    """HParameterSet.HChCompose 의 셋 Protocol."""

    CharSize: int
    Chars: str
    CheckCompose: int
    CircleType: int
    TextDir: int


@dataclass
class ChCompose(ParameterAction):
    """글자 겹침의 크기·문자·종류와 방향을 설정한다."""

    action_id: ClassVar[str] = "ComposeChars"  # 공식 문서 확인 (ActionObject.pdf)
    set_name: ClassVar[str] = "HChCompose"
    char_size: int | None = None
    chars: str | None = None
    check_compose: int | None = None
    circle_type: int | None = None
    text_dir: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HChComposeSet", pset)
        if self.char_size is not None:
            s.CharSize = self.char_size
        if self.chars is not None:
            s.Chars = self.chars
        if self.check_compose is not None:
            s.CheckCompose = self.check_compose
        if self.circle_type is not None:
            s.CircleType = self.circle_type
        if self.text_dir is not None:
            s.TextDir = self.text_dir


class HChComposeShapesSet(HasHSet, Protocol):
    """HParameterSet.HChComposeShapes 의 셋 Protocol."""


@dataclass
class ChComposeShapes(ParameterAction):
    """글자 겹침을 도형으로 변환한다."""

    action_id: ClassVar[str] = (
        "ChComposeShapes"  # TODO: 미검증 — 공식 문서에 없음, CreateAction 프로브 필요
    )
    set_name: ClassVar[str] = "HChComposeShapes"

    def fill(self, pset: object) -> None: ...


class HChangeRomeSet(HasHSet, Protocol):
    """HParameterSet.HChangeRome 의 셋 Protocol."""

    HanString: str
    RomeString: str
    option: int


@dataclass
class ChangeRome(ParameterAction):
    """한글과 로마자 변환 문자열 및 옵션을 설정한다."""

    action_id: ClassVar[str] = "ChangeRome"
    set_name: ClassVar[str] = "HChangeRome"
    han_string: str | None = None
    rome_string: str | None = None
    option: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HChangeRomeSet", pset)
        if self.han_string is not None:
            s.HanString = self.han_string
        if self.rome_string is not None:
            s.RomeString = self.rome_string
        if self.option is not None:
            s.option = self.option


class HChangeRomeUserSet(HasHSet, Protocol):
    """HParameterSet.HChangeRomeUser 의 셋 Protocol."""


@dataclass
class ChangeRomeUser(ParameterAction):
    """사용자 정의 로마자 변환을 수행한다.

    동일 셋을 쓰는 다른 액션: ChangeRome User String
    """

    action_id: ClassVar[str] = (
        "ChangeRome User"  # 문서 원문(공백 포함) — TODO: 런타임 검증 필요
    )
    set_name: ClassVar[str] = "HChangeRomeUser"

    def fill(self, pset: object) -> None: ...


class HDeleteCtrlsSet(HasHSet, Protocol):
    """HParameterSet.HDeleteCtrls 의 셋 Protocol."""


@dataclass
class DeleteCtrls(ParameterAction):
    """선택 영역의 컨트롤(개체)을 삭제한다."""

    action_id: ClassVar[str] = "DeleteCtrls"
    set_name: ClassVar[str] = "HDeleteCtrls"

    def fill(self, pset: object) -> None: ...


class HDeletePageSet(HasHSet, Protocol):
    """HParameterSet.HDeletePage 의 셋 Protocol."""

    Range: int
    RangeCustom: str
    UsingPagenum: int


@dataclass
class DeletePage(ParameterAction):
    """지정한 범위의 페이지를 삭제한다."""

    action_id: ClassVar[str] = "DeletePage"
    set_name: ClassVar[str] = "HDeletePage"
    range: int | None = None
    range_custom: str | None = None
    using_pagenum: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HDeletePageSet", pset)
        if self.range is not None:
            s.Range = self.range
        if self.range_custom is not None:
            s.RangeCustom = self.range_custom
        if self.using_pagenum is not None:
            s.UsingPagenum = self.using_pagenum
