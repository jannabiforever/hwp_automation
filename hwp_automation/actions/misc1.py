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

    action_id: ClassVar[str] = "ActionCmdStatus"  # TODO: 런타임 검증 (셋명 기반 추정)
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
    """상호 참조 액션의 명령 문자열을 설정한다."""

    action_id: ClassVar[str] = "ActionCrossRef"  # TODO: 런타임 검증 (셋명 기반 추정)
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

    action_id: ClassVar[str] = "AutoFill"  # TODO: 런타임 검증 (셋명 기반 추정)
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
    """자동 번호의 시작 값과 번호 형식/종류를 설정한다."""

    action_id: ClassVar[str] = "AutoNum"  # TODO: 런타임 검증 (셋명 기반 추정)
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


class HBorderFillSet(HasHSet, Protocol):
    """HParameterSet.HBorderFill 의 셋 Protocol."""

    BackSlashFlag: int
    BorderColorBottom: int
    BorderColorRight: int
    BorderColorTop: int
    BorderCorlorLeft: int
    BorderFill3D: int
    BorderTypeBottom: int
    BorderTypeLeft: int
    BorderTypeRight: int
    BorderTypeTop: int
    BorderWidthBottom: int
    BorderWidthLeft: int
    BorderWidthRight: int
    BorderWidthTop: int
    BreakCellSeparateLine: int
    CenterLineFlag: int
    CounterBackSlashFlag: int
    CounterSlashFlag: int
    CrookedSlashFlag: int
    CrookedSlashFlag1: int
    CrookedSlashFlag2: int
    DiagonalColor: int
    DiagonalType: int
    DiagonalWidth: int
    ShadeFaceColorIncDec: int
    Shadow: int
    SlashFlag: int


@dataclass
class BorderFill(ParameterAction):
    """테두리/배경의 색·종류·굵기와 대각선/그림자 등을 설정한다."""

    action_id: ClassVar[str] = "BorderFill"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HBorderFill"
    back_slash_flag: int | None = None
    border_color_bottom: int | None = None
    border_color_right: int | None = None
    border_color_top: int | None = None
    border_corlor_left: int | None = None
    border_fill3_d: int | None = None
    border_type_bottom: int | None = None
    border_type_left: int | None = None
    border_type_right: int | None = None
    border_type_top: int | None = None
    border_width_bottom: int | None = None
    border_width_left: int | None = None
    border_width_right: int | None = None
    border_width_top: int | None = None
    break_cell_separate_line: int | None = None
    center_line_flag: int | None = None
    counter_back_slash_flag: int | None = None
    counter_slash_flag: int | None = None
    crooked_slash_flag: int | None = None
    crooked_slash_flag1: int | None = None
    crooked_slash_flag2: int | None = None
    diagonal_color: int | None = None
    diagonal_type: int | None = None
    diagonal_width: int | None = None
    shade_face_color_inc_dec: int | None = None
    shadow: int | None = None
    slash_flag: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HBorderFillSet", pset)
        if self.back_slash_flag is not None:
            s.BackSlashFlag = self.back_slash_flag
        if self.border_color_bottom is not None:
            s.BorderColorBottom = self.border_color_bottom
        if self.border_color_right is not None:
            s.BorderColorRight = self.border_color_right
        if self.border_color_top is not None:
            s.BorderColorTop = self.border_color_top
        if self.border_corlor_left is not None:
            s.BorderCorlorLeft = self.border_corlor_left
        if self.border_fill3_d is not None:
            s.BorderFill3D = self.border_fill3_d
        if self.border_type_bottom is not None:
            s.BorderTypeBottom = self.border_type_bottom
        if self.border_type_left is not None:
            s.BorderTypeLeft = self.border_type_left
        if self.border_type_right is not None:
            s.BorderTypeRight = self.border_type_right
        if self.border_type_top is not None:
            s.BorderTypeTop = self.border_type_top
        if self.border_width_bottom is not None:
            s.BorderWidthBottom = self.border_width_bottom
        if self.border_width_left is not None:
            s.BorderWidthLeft = self.border_width_left
        if self.border_width_right is not None:
            s.BorderWidthRight = self.border_width_right
        if self.border_width_top is not None:
            s.BorderWidthTop = self.border_width_top
        if self.break_cell_separate_line is not None:
            s.BreakCellSeparateLine = self.break_cell_separate_line
        if self.center_line_flag is not None:
            s.CenterLineFlag = self.center_line_flag
        if self.counter_back_slash_flag is not None:
            s.CounterBackSlashFlag = self.counter_back_slash_flag
        if self.counter_slash_flag is not None:
            s.CounterSlashFlag = self.counter_slash_flag
        if self.crooked_slash_flag is not None:
            s.CrookedSlashFlag = self.crooked_slash_flag
        if self.crooked_slash_flag1 is not None:
            s.CrookedSlashFlag1 = self.crooked_slash_flag1
        if self.crooked_slash_flag2 is not None:
            s.CrookedSlashFlag2 = self.crooked_slash_flag2
        if self.diagonal_color is not None:
            s.DiagonalColor = self.diagonal_color
        if self.diagonal_type is not None:
            s.DiagonalType = self.diagonal_type
        if self.diagonal_width is not None:
            s.DiagonalWidth = self.diagonal_width
        if self.shade_face_color_inc_dec is not None:
            s.ShadeFaceColorIncDec = self.shade_face_color_inc_dec
        if self.shadow is not None:
            s.Shadow = self.shadow
        if self.slash_flag is not None:
            s.SlashFlag = self.slash_flag


class HBorderFillExtSet(HasHSet, Protocol):
    """HParameterSet.HBorderFillExt 의 셋 Protocol."""

    ColorHorz: int
    ColorVert: int
    TypeHorz: int
    TypeVert: int
    WidthHorz: int
    WidthVert: int


@dataclass
class BorderFillExt(ParameterAction):
    """가로/세로 테두리의 색·종류·굵기를 설정한다."""

    action_id: ClassVar[str] = "BorderFillExt"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HBorderFillExt"
    color_horz: int | None = None
    color_vert: int | None = None
    type_horz: int | None = None
    type_vert: int | None = None
    width_horz: int | None = None
    width_vert: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HBorderFillExtSet", pset)
        if self.color_horz is not None:
            s.ColorHorz = self.color_horz
        if self.color_vert is not None:
            s.ColorVert = self.color_vert
        if self.type_horz is not None:
            s.TypeHorz = self.type_horz
        if self.type_vert is not None:
            s.TypeVert = self.type_vert
        if self.width_horz is not None:
            s.WidthHorz = self.width_horz
        if self.width_vert is not None:
            s.WidthVert = self.width_vert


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

    action_id: ClassVar[str] = "ChCompose"  # TODO: 런타임 검증 (셋명 기반 추정)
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

    action_id: ClassVar[str] = "ChComposeShapes"  # TODO: 런타임 검증 (셋명 기반 추정)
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

    action_id: ClassVar[str] = "ChangeRome"  # TODO: 런타임 검증 (셋명 기반 추정)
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
    """사용자 정의 로마자 변환을 수행한다."""

    action_id: ClassVar[str] = "ChangeRomeUser"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HChangeRomeUser"

    def fill(self, pset: object) -> None: ...


class HDeleteCtrlsSet(HasHSet, Protocol):
    """HParameterSet.HDeleteCtrls 의 셋 Protocol."""


@dataclass
class DeleteCtrls(ParameterAction):
    """선택 영역의 컨트롤(개체)을 삭제한다."""

    action_id: ClassVar[str] = "DeleteCtrls"  # TODO: 런타임 검증 (셋명 기반 추정)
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

    action_id: ClassVar[str] = "DeletePage"  # TODO: 런타임 검증 (셋명 기반 추정)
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
