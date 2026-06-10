"""기타 액션 빌더 (LunarToSolar~ParaShape).

``tools/_specs/misc7.json`` 명세에서 생성된 H* 파라미터셋 빌더 모음.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar, Protocol, cast

from .._com import HasHSet
from .base import ParameterAction


class HLunarToSolarSet(HasHSet, Protocol):
    """HParameterSet.HLunarToSolar 의 셋 Protocol."""

    Day: int
    Month: int
    Year: int


@dataclass
class LunarToSolar(ParameterAction):
    """음력 날짜를 양력으로 변환한다."""

    action_id: ClassVar[str] = "LunarToSolar"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HLunarToSolar"
    day: int | None = None
    month: int | None = None
    year: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HLunarToSolarSet", pset)
        if self.day is not None:
            s.Day = self.day
        if self.month is not None:
            s.Month = self.month
        if self.year is not None:
            s.Year = self.year


class HMailMergeGenerateSet(HasHSet, Protocol):
    """HParameterSet.HMailMergeGenerate 의 셋 Protocol."""

    Continue: int
    DbfCode: int
    DbfPath: str
    Field: str
    FieldUpdate: int
    HwpId: int
    HwpPath: str
    Input: int
    NxlPath: str
    Output: int
    Subject: str
    filename: str
    type: int


@dataclass
class MailMergeGenerate(ParameterAction):
    """메일 머지를 실행해 결과 문서를 생성한다."""

    action_id: ClassVar[str] = "MailMergeGenerate"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HMailMergeGenerate"
    continue_: int | None = None
    dbf_code: int | None = None
    dbf_path: str | None = None
    field: str | None = None
    field_update: int | None = None
    hwp_id: int | None = None
    hwp_path: str | None = None
    input: int | None = None
    nxl_path: str | None = None
    output: int | None = None
    subject: str | None = None
    filename: str | None = None
    type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HMailMergeGenerateSet", pset)
        if self.continue_ is not None:
            s.Continue = self.continue_
        if self.dbf_code is not None:
            s.DbfCode = self.dbf_code
        if self.dbf_path is not None:
            s.DbfPath = self.dbf_path
        if self.field is not None:
            s.Field = self.field
        if self.field_update is not None:
            s.FieldUpdate = self.field_update
        if self.hwp_id is not None:
            s.HwpId = self.hwp_id
        if self.hwp_path is not None:
            s.HwpPath = self.hwp_path
        if self.input is not None:
            s.Input = self.input
        if self.nxl_path is not None:
            s.NxlPath = self.nxl_path
        if self.output is not None:
            s.Output = self.output
        if self.subject is not None:
            s.Subject = self.subject
        if self.filename is not None:
            s.filename = self.filename
        if self.type is not None:
            s.type = self.type


class HMakeContentsSet(HasHSet, Protocol):
    """HParameterSet.HMakeContents 의 셋 Protocol."""

    AutoTabRight: int
    Hyperlink: int
    Leader: int
    Level: int
    Make: int
    OutFileName: str
    Position: int
    StyleName: str
    type: int


@dataclass
class MakeContents(ParameterAction):
    """차례(목차)를 생성한다."""

    action_id: ClassVar[str] = "MakeContents"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HMakeContents"
    auto_tab_right: int | None = None
    hyperlink: int | None = None
    leader: int | None = None
    level: int | None = None
    make: int | None = None
    out_file_name: str | None = None
    position: int | None = None
    style_name: str | None = None
    type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HMakeContentsSet", pset)
        if self.auto_tab_right is not None:
            s.AutoTabRight = self.auto_tab_right
        if self.hyperlink is not None:
            s.Hyperlink = self.hyperlink
        if self.leader is not None:
            s.Leader = self.leader
        if self.level is not None:
            s.Level = self.level
        if self.make is not None:
            s.Make = self.make
        if self.out_file_name is not None:
            s.OutFileName = self.out_file_name
        if self.position is not None:
            s.Position = self.position
        if self.style_name is not None:
            s.StyleName = self.style_name
        if self.type is not None:
            s.type = self.type


class HMarkpenShapeSet(HasHSet, Protocol):
    """HParameterSet.HMarkpenShape 의 셋 Protocol."""

    Color: int


@dataclass
class MarkpenShape(ParameterAction):
    """형광펜 색상을 설정한다."""

    action_id: ClassVar[str] = "MarkpenShape"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HMarkpenShape"
    color: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HMarkpenShapeSet", pset)
        if self.color is not None:
            s.Color = self.color


class HMasterPageSet(HasHSet, Protocol):
    """HParameterSet.HMasterPage 의 셋 Protocol."""

    ApplyTo: int
    CopySectionNumber: int
    Duplicate: int
    Front: int
    type: int


@dataclass
class MasterPage(ParameterAction):
    """바탕쪽을 설정한다."""

    action_id: ClassVar[str] = "MasterPage"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HMasterPage"
    apply_to: int | None = None
    copy_section_number: int | None = None
    duplicate: int | None = None
    front: int | None = None
    type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HMasterPageSet", pset)
        if self.apply_to is not None:
            s.ApplyTo = self.apply_to
        if self.copy_section_number is not None:
            s.CopySectionNumber = self.copy_section_number
        if self.duplicate is not None:
            s.Duplicate = self.duplicate
        if self.front is not None:
            s.Front = self.front
        if self.type is not None:
            s.type = self.type


class HMemoShapeSet(HasHSet, Protocol):
    """HParameterSet.HMemoShape 의 셋 Protocol."""

    ActiveFillColor: int
    FillColor: int
    LineColor: int
    LineType: int
    LineWidth: int
    MemoType: int
    Width: int


@dataclass
class MemoShape(ParameterAction):
    """메모 모양을 설정한다."""

    action_id: ClassVar[str] = "MemoShape"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HMemoShape"
    active_fill_color: int | None = None
    fill_color: int | None = None
    line_color: int | None = None
    line_type: int | None = None
    line_width: int | None = None
    memo_type: int | None = None
    width: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HMemoShapeSet", pset)
        if self.active_fill_color is not None:
            s.ActiveFillColor = self.active_fill_color
        if self.fill_color is not None:
            s.FillColor = self.fill_color
        if self.line_color is not None:
            s.LineColor = self.line_color
        if self.line_type is not None:
            s.LineType = self.line_type
        if self.line_width is not None:
            s.LineWidth = self.line_width
        if self.memo_type is not None:
            s.MemoType = self.memo_type
        if self.width is not None:
            s.Width = self.width


class HMessageSetSet(HasHSet, Protocol):
    """HParameterSet.HMessageSet 의 셋 Protocol."""

    string: str


@dataclass
class MessageSet(ParameterAction):
    """메시지 문자열을 설정한다."""

    action_id: ClassVar[str] = "MessageSet"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HMessageSet"
    string: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HMessageSetSet", pset)
        if self.string is not None:
            s.string = self.string


class HMousePosSet(HasHSet, Protocol):
    """HParameterSet.HMousePos 의 셋 Protocol."""

    Page: int
    X: int
    XRelTo: int
    Y: int
    YRelTo: int


@dataclass
class MousePos(ParameterAction):
    """마우스 위치를 설정한다."""

    action_id: ClassVar[str] = "MousePos"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HMousePos"
    page: int | None = None
    x: int | None = None
    x_rel_to: int | None = None
    y: int | None = None
    y_rel_to: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HMousePosSet", pset)
        if self.page is not None:
            s.Page = self.page
        if self.x is not None:
            s.X = self.x
        if self.x_rel_to is not None:
            s.XRelTo = self.x_rel_to
        if self.y is not None:
            s.Y = self.y
        if self.y_rel_to is not None:
            s.YRelTo = self.y_rel_to


class HMoviePropertiesSet(HasHSet, Protocol):
    """HParameterSet.HMovieProperties 의 셋 Protocol."""

    AutoPlay: int
    AutoRewind: int
    Base: str
    Caption: str
    EnablePos: int
    EnableTrack: int
    ShowAudio: int
    ShowChaption: int
    ShowCtrlPanel: int
    ShowMenu: int
    ShowPosCtrl: int
    ShowStatus: int
    ShowTrackBar: int


@dataclass
class MovieProperties(ParameterAction):
    """동영상 개체 속성을 설정한다."""

    action_id: ClassVar[str] = "MovieProperties"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HMovieProperties"
    auto_play: int | None = None
    auto_rewind: int | None = None
    base: str | None = None
    caption: str | None = None
    enable_pos: int | None = None
    enable_track: int | None = None
    show_audio: int | None = None
    show_chaption: int | None = None
    show_ctrl_panel: int | None = None
    show_menu: int | None = None
    show_pos_ctrl: int | None = None
    show_status: int | None = None
    show_track_bar: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HMoviePropertiesSet", pset)
        if self.auto_play is not None:
            s.AutoPlay = self.auto_play
        if self.auto_rewind is not None:
            s.AutoRewind = self.auto_rewind
        if self.base is not None:
            s.Base = self.base
        if self.caption is not None:
            s.Caption = self.caption
        if self.enable_pos is not None:
            s.EnablePos = self.enable_pos
        if self.enable_track is not None:
            s.EnableTrack = self.enable_track
        if self.show_audio is not None:
            s.ShowAudio = self.show_audio
        if self.show_chaption is not None:
            s.ShowChaption = self.show_chaption
        if self.show_ctrl_panel is not None:
            s.ShowCtrlPanel = self.show_ctrl_panel
        if self.show_menu is not None:
            s.ShowMenu = self.show_menu
        if self.show_pos_ctrl is not None:
            s.ShowPosCtrl = self.show_pos_ctrl
        if self.show_status is not None:
            s.ShowStatus = self.show_status
        if self.show_track_bar is not None:
            s.ShowTrackBar = self.show_track_bar


class HNumberingShapeSet(HasHSet, Protocol):
    """HParameterSet.HNumberingShape 의 셋 Protocol."""

    AlignmentLevel0: int
    AlignmentLevel1: int
    AlignmentLevel2: int
    AlignmentLevel3: int
    AlignmentLevel4: int
    AlignmentLevel5: int
    AlignmentLevel6: int
    AlignmentLevel7: int
    AlignmentLevel8: int
    AlignmentLevel9: int
    AutoIndentLevel0: int
    AutoIndentLevel1: int
    AutoIndentLevel2: int
    AutoIndentLevel3: int
    AutoIndentLevel4: int
    AutoIndentLevel5: int
    AutoIndentLevel6: int
    AutoIndentLevel7: int
    AutoIndentLevel8: int
    AutoIndentLevel9: int
    HasCharShapeLevel0: int
    HasCharShapeLevel1: int
    HasCharShapeLevel2: int
    HasCharShapeLevel3: int
    HasCharShapeLevel4: int
    HasCharShapeLevel5: int
    HasCharShapeLevel6: int
    HasCharShapeLevel7: int
    HasCharShapeLevel8: int
    HasCharShapeLevel9: int
    NewList: int
    NumFormatLevel0: int
    NumFormatLevel1: int
    NumFormatLevel2: int
    NumFormatLevel3: int
    NumFormatLevel4: int
    NumFormatLevel5: int
    NumFormatLevel6: int
    NumFormatLevel7: int
    NumFormatLevel8: int
    NumFormatLevel9: int
    StartNumber: int
    StartNumber0: int
    StartNumber1: int
    StartNumber2: int
    StartNumber3: int
    StartNumber4: int
    StartNumber5: int
    StartNumber6: int
    StartNumber7: int
    StartNumber8: int
    StartNumber9: int
    StrFormatLevel0: str
    StrFormatLevel1: str
    StrFormatLevel2: str
    StrFormatLevel3: str
    StrFormatLevel4: str
    StrFormatLevel5: str
    StrFormatLevel6: str
    StrFormatLevel7: str
    StrFormatLevel8: str
    StrFormatLevel9: str
    TextOffsetLevel0: int
    TextOffsetLevel1: int
    TextOffsetLevel2: int
    TextOffsetLevel3: int
    TextOffsetLevel4: int
    TextOffsetLevel5: int
    TextOffsetLevel6: int
    TextOffsetLevel7: int
    TextOffsetLevel8: int
    TextOffsetLevel9: int
    TextOffsetTypeLevel0: int
    TextOffsetTypeLevel1: int
    TextOffsetTypeLevel2: int
    TextOffsetTypeLevel3: int
    TextOffsetTypeLevel4: int
    TextOffsetTypeLevel5: int
    TextOffsetTypeLevel6: int
    TextOffsetTypeLevel7: int
    TextOffsetTypeLevel8: int
    TextOffsetTypeLevel9: int
    UseInstWidthLevel0: int
    UseInstWidthLevel1: int
    UseInstWidthLevel2: int
    UseInstWidthLevel3: int
    UseInstWidthLevel4: int
    UseInstWidthLevel5: int
    UseInstWidthLevel6: int
    UseInstWidthLevel7: int
    UseInstWidthLevel8: int
    UseInstWidthLevel9: int
    WidthAdjustLevel0: int
    WidthAdjustLevel1: int
    WidthAdjustLevel2: int
    WidthAdjustLevel3: int
    WidthAdjustLevel4: int
    WidthAdjustLevel5: int
    WidthAdjustLevel6: int
    WidthAdjustLevel7: int
    WidthAdjustLevel8: int
    WidthAdjustLevel9: int


@dataclass
class NumberingShape(ParameterAction):
    """문단 번호 모양을 설정한다."""

    action_id: ClassVar[str] = "NumberingShape"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HNumberingShape"
    alignment_level0: int | None = None
    alignment_level1: int | None = None
    alignment_level2: int | None = None
    alignment_level3: int | None = None
    alignment_level4: int | None = None
    alignment_level5: int | None = None
    alignment_level6: int | None = None
    alignment_level7: int | None = None
    alignment_level8: int | None = None
    alignment_level9: int | None = None
    auto_indent_level0: int | None = None
    auto_indent_level1: int | None = None
    auto_indent_level2: int | None = None
    auto_indent_level3: int | None = None
    auto_indent_level4: int | None = None
    auto_indent_level5: int | None = None
    auto_indent_level6: int | None = None
    auto_indent_level7: int | None = None
    auto_indent_level8: int | None = None
    auto_indent_level9: int | None = None
    has_char_shape_level0: int | None = None
    has_char_shape_level1: int | None = None
    has_char_shape_level2: int | None = None
    has_char_shape_level3: int | None = None
    has_char_shape_level4: int | None = None
    has_char_shape_level5: int | None = None
    has_char_shape_level6: int | None = None
    has_char_shape_level7: int | None = None
    has_char_shape_level8: int | None = None
    has_char_shape_level9: int | None = None
    new_list: int | None = None
    num_format_level0: int | None = None
    num_format_level1: int | None = None
    num_format_level2: int | None = None
    num_format_level3: int | None = None
    num_format_level4: int | None = None
    num_format_level5: int | None = None
    num_format_level6: int | None = None
    num_format_level7: int | None = None
    num_format_level8: int | None = None
    num_format_level9: int | None = None
    start_number: int | None = None
    start_number0: int | None = None
    start_number1: int | None = None
    start_number2: int | None = None
    start_number3: int | None = None
    start_number4: int | None = None
    start_number5: int | None = None
    start_number6: int | None = None
    start_number7: int | None = None
    start_number8: int | None = None
    start_number9: int | None = None
    str_format_level0: str | None = None
    str_format_level1: str | None = None
    str_format_level2: str | None = None
    str_format_level3: str | None = None
    str_format_level4: str | None = None
    str_format_level5: str | None = None
    str_format_level6: str | None = None
    str_format_level7: str | None = None
    str_format_level8: str | None = None
    str_format_level9: str | None = None
    text_offset_level0: int | None = None
    text_offset_level1: int | None = None
    text_offset_level2: int | None = None
    text_offset_level3: int | None = None
    text_offset_level4: int | None = None
    text_offset_level5: int | None = None
    text_offset_level6: int | None = None
    text_offset_level7: int | None = None
    text_offset_level8: int | None = None
    text_offset_level9: int | None = None
    text_offset_type_level0: int | None = None
    text_offset_type_level1: int | None = None
    text_offset_type_level2: int | None = None
    text_offset_type_level3: int | None = None
    text_offset_type_level4: int | None = None
    text_offset_type_level5: int | None = None
    text_offset_type_level6: int | None = None
    text_offset_type_level7: int | None = None
    text_offset_type_level8: int | None = None
    text_offset_type_level9: int | None = None
    use_inst_width_level0: int | None = None
    use_inst_width_level1: int | None = None
    use_inst_width_level2: int | None = None
    use_inst_width_level3: int | None = None
    use_inst_width_level4: int | None = None
    use_inst_width_level5: int | None = None
    use_inst_width_level6: int | None = None
    use_inst_width_level7: int | None = None
    use_inst_width_level8: int | None = None
    use_inst_width_level9: int | None = None
    width_adjust_level0: int | None = None
    width_adjust_level1: int | None = None
    width_adjust_level2: int | None = None
    width_adjust_level3: int | None = None
    width_adjust_level4: int | None = None
    width_adjust_level5: int | None = None
    width_adjust_level6: int | None = None
    width_adjust_level7: int | None = None
    width_adjust_level8: int | None = None
    width_adjust_level9: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HNumberingShapeSet", pset)
        if self.alignment_level0 is not None:
            s.AlignmentLevel0 = self.alignment_level0
        if self.alignment_level1 is not None:
            s.AlignmentLevel1 = self.alignment_level1
        if self.alignment_level2 is not None:
            s.AlignmentLevel2 = self.alignment_level2
        if self.alignment_level3 is not None:
            s.AlignmentLevel3 = self.alignment_level3
        if self.alignment_level4 is not None:
            s.AlignmentLevel4 = self.alignment_level4
        if self.alignment_level5 is not None:
            s.AlignmentLevel5 = self.alignment_level5
        if self.alignment_level6 is not None:
            s.AlignmentLevel6 = self.alignment_level6
        if self.alignment_level7 is not None:
            s.AlignmentLevel7 = self.alignment_level7
        if self.alignment_level8 is not None:
            s.AlignmentLevel8 = self.alignment_level8
        if self.alignment_level9 is not None:
            s.AlignmentLevel9 = self.alignment_level9
        if self.auto_indent_level0 is not None:
            s.AutoIndentLevel0 = self.auto_indent_level0
        if self.auto_indent_level1 is not None:
            s.AutoIndentLevel1 = self.auto_indent_level1
        if self.auto_indent_level2 is not None:
            s.AutoIndentLevel2 = self.auto_indent_level2
        if self.auto_indent_level3 is not None:
            s.AutoIndentLevel3 = self.auto_indent_level3
        if self.auto_indent_level4 is not None:
            s.AutoIndentLevel4 = self.auto_indent_level4
        if self.auto_indent_level5 is not None:
            s.AutoIndentLevel5 = self.auto_indent_level5
        if self.auto_indent_level6 is not None:
            s.AutoIndentLevel6 = self.auto_indent_level6
        if self.auto_indent_level7 is not None:
            s.AutoIndentLevel7 = self.auto_indent_level7
        if self.auto_indent_level8 is not None:
            s.AutoIndentLevel8 = self.auto_indent_level8
        if self.auto_indent_level9 is not None:
            s.AutoIndentLevel9 = self.auto_indent_level9
        if self.has_char_shape_level0 is not None:
            s.HasCharShapeLevel0 = self.has_char_shape_level0
        if self.has_char_shape_level1 is not None:
            s.HasCharShapeLevel1 = self.has_char_shape_level1
        if self.has_char_shape_level2 is not None:
            s.HasCharShapeLevel2 = self.has_char_shape_level2
        if self.has_char_shape_level3 is not None:
            s.HasCharShapeLevel3 = self.has_char_shape_level3
        if self.has_char_shape_level4 is not None:
            s.HasCharShapeLevel4 = self.has_char_shape_level4
        if self.has_char_shape_level5 is not None:
            s.HasCharShapeLevel5 = self.has_char_shape_level5
        if self.has_char_shape_level6 is not None:
            s.HasCharShapeLevel6 = self.has_char_shape_level6
        if self.has_char_shape_level7 is not None:
            s.HasCharShapeLevel7 = self.has_char_shape_level7
        if self.has_char_shape_level8 is not None:
            s.HasCharShapeLevel8 = self.has_char_shape_level8
        if self.has_char_shape_level9 is not None:
            s.HasCharShapeLevel9 = self.has_char_shape_level9
        if self.new_list is not None:
            s.NewList = self.new_list
        if self.num_format_level0 is not None:
            s.NumFormatLevel0 = self.num_format_level0
        if self.num_format_level1 is not None:
            s.NumFormatLevel1 = self.num_format_level1
        if self.num_format_level2 is not None:
            s.NumFormatLevel2 = self.num_format_level2
        if self.num_format_level3 is not None:
            s.NumFormatLevel3 = self.num_format_level3
        if self.num_format_level4 is not None:
            s.NumFormatLevel4 = self.num_format_level4
        if self.num_format_level5 is not None:
            s.NumFormatLevel5 = self.num_format_level5
        if self.num_format_level6 is not None:
            s.NumFormatLevel6 = self.num_format_level6
        if self.num_format_level7 is not None:
            s.NumFormatLevel7 = self.num_format_level7
        if self.num_format_level8 is not None:
            s.NumFormatLevel8 = self.num_format_level8
        if self.num_format_level9 is not None:
            s.NumFormatLevel9 = self.num_format_level9
        if self.start_number is not None:
            s.StartNumber = self.start_number
        if self.start_number0 is not None:
            s.StartNumber0 = self.start_number0
        if self.start_number1 is not None:
            s.StartNumber1 = self.start_number1
        if self.start_number2 is not None:
            s.StartNumber2 = self.start_number2
        if self.start_number3 is not None:
            s.StartNumber3 = self.start_number3
        if self.start_number4 is not None:
            s.StartNumber4 = self.start_number4
        if self.start_number5 is not None:
            s.StartNumber5 = self.start_number5
        if self.start_number6 is not None:
            s.StartNumber6 = self.start_number6
        if self.start_number7 is not None:
            s.StartNumber7 = self.start_number7
        if self.start_number8 is not None:
            s.StartNumber8 = self.start_number8
        if self.start_number9 is not None:
            s.StartNumber9 = self.start_number9
        if self.str_format_level0 is not None:
            s.StrFormatLevel0 = self.str_format_level0
        if self.str_format_level1 is not None:
            s.StrFormatLevel1 = self.str_format_level1
        if self.str_format_level2 is not None:
            s.StrFormatLevel2 = self.str_format_level2
        if self.str_format_level3 is not None:
            s.StrFormatLevel3 = self.str_format_level3
        if self.str_format_level4 is not None:
            s.StrFormatLevel4 = self.str_format_level4
        if self.str_format_level5 is not None:
            s.StrFormatLevel5 = self.str_format_level5
        if self.str_format_level6 is not None:
            s.StrFormatLevel6 = self.str_format_level6
        if self.str_format_level7 is not None:
            s.StrFormatLevel7 = self.str_format_level7
        if self.str_format_level8 is not None:
            s.StrFormatLevel8 = self.str_format_level8
        if self.str_format_level9 is not None:
            s.StrFormatLevel9 = self.str_format_level9
        if self.text_offset_level0 is not None:
            s.TextOffsetLevel0 = self.text_offset_level0
        if self.text_offset_level1 is not None:
            s.TextOffsetLevel1 = self.text_offset_level1
        if self.text_offset_level2 is not None:
            s.TextOffsetLevel2 = self.text_offset_level2
        if self.text_offset_level3 is not None:
            s.TextOffsetLevel3 = self.text_offset_level3
        if self.text_offset_level4 is not None:
            s.TextOffsetLevel4 = self.text_offset_level4
        if self.text_offset_level5 is not None:
            s.TextOffsetLevel5 = self.text_offset_level5
        if self.text_offset_level6 is not None:
            s.TextOffsetLevel6 = self.text_offset_level6
        if self.text_offset_level7 is not None:
            s.TextOffsetLevel7 = self.text_offset_level7
        if self.text_offset_level8 is not None:
            s.TextOffsetLevel8 = self.text_offset_level8
        if self.text_offset_level9 is not None:
            s.TextOffsetLevel9 = self.text_offset_level9
        if self.text_offset_type_level0 is not None:
            s.TextOffsetTypeLevel0 = self.text_offset_type_level0
        if self.text_offset_type_level1 is not None:
            s.TextOffsetTypeLevel1 = self.text_offset_type_level1
        if self.text_offset_type_level2 is not None:
            s.TextOffsetTypeLevel2 = self.text_offset_type_level2
        if self.text_offset_type_level3 is not None:
            s.TextOffsetTypeLevel3 = self.text_offset_type_level3
        if self.text_offset_type_level4 is not None:
            s.TextOffsetTypeLevel4 = self.text_offset_type_level4
        if self.text_offset_type_level5 is not None:
            s.TextOffsetTypeLevel5 = self.text_offset_type_level5
        if self.text_offset_type_level6 is not None:
            s.TextOffsetTypeLevel6 = self.text_offset_type_level6
        if self.text_offset_type_level7 is not None:
            s.TextOffsetTypeLevel7 = self.text_offset_type_level7
        if self.text_offset_type_level8 is not None:
            s.TextOffsetTypeLevel8 = self.text_offset_type_level8
        if self.text_offset_type_level9 is not None:
            s.TextOffsetTypeLevel9 = self.text_offset_type_level9
        if self.use_inst_width_level0 is not None:
            s.UseInstWidthLevel0 = self.use_inst_width_level0
        if self.use_inst_width_level1 is not None:
            s.UseInstWidthLevel1 = self.use_inst_width_level1
        if self.use_inst_width_level2 is not None:
            s.UseInstWidthLevel2 = self.use_inst_width_level2
        if self.use_inst_width_level3 is not None:
            s.UseInstWidthLevel3 = self.use_inst_width_level3
        if self.use_inst_width_level4 is not None:
            s.UseInstWidthLevel4 = self.use_inst_width_level4
        if self.use_inst_width_level5 is not None:
            s.UseInstWidthLevel5 = self.use_inst_width_level5
        if self.use_inst_width_level6 is not None:
            s.UseInstWidthLevel6 = self.use_inst_width_level6
        if self.use_inst_width_level7 is not None:
            s.UseInstWidthLevel7 = self.use_inst_width_level7
        if self.use_inst_width_level8 is not None:
            s.UseInstWidthLevel8 = self.use_inst_width_level8
        if self.use_inst_width_level9 is not None:
            s.UseInstWidthLevel9 = self.use_inst_width_level9
        if self.width_adjust_level0 is not None:
            s.WidthAdjustLevel0 = self.width_adjust_level0
        if self.width_adjust_level1 is not None:
            s.WidthAdjustLevel1 = self.width_adjust_level1
        if self.width_adjust_level2 is not None:
            s.WidthAdjustLevel2 = self.width_adjust_level2
        if self.width_adjust_level3 is not None:
            s.WidthAdjustLevel3 = self.width_adjust_level3
        if self.width_adjust_level4 is not None:
            s.WidthAdjustLevel4 = self.width_adjust_level4
        if self.width_adjust_level5 is not None:
            s.WidthAdjustLevel5 = self.width_adjust_level5
        if self.width_adjust_level6 is not None:
            s.WidthAdjustLevel6 = self.width_adjust_level6
        if self.width_adjust_level7 is not None:
            s.WidthAdjustLevel7 = self.width_adjust_level7
        if self.width_adjust_level8 is not None:
            s.WidthAdjustLevel8 = self.width_adjust_level8
        if self.width_adjust_level9 is not None:
            s.WidthAdjustLevel9 = self.width_adjust_level9


class HOleCreationSet(HasHSet, Protocol):
    """HParameterSet.HOleCreation 의 셋 Protocol."""

    Aspect: int
    Clsid: str
    IconMM: int
    IconMetafile: int
    IconXext: int
    IconYext: int
    InnerOCX: int
    Path: str
    type: int


@dataclass
class OleCreation(ParameterAction):
    """OLE 개체를 생성한다."""

    action_id: ClassVar[str] = "OleCreation"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HOleCreation"
    aspect: int | None = None
    clsid: str | None = None
    icon_mm: int | None = None
    icon_metafile: int | None = None
    icon_xext: int | None = None
    icon_yext: int | None = None
    inner_ocx: int | None = None
    path: str | None = None
    type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HOleCreationSet", pset)
        if self.aspect is not None:
            s.Aspect = self.aspect
        if self.clsid is not None:
            s.Clsid = self.clsid
        if self.icon_mm is not None:
            s.IconMM = self.icon_mm
        if self.icon_metafile is not None:
            s.IconMetafile = self.icon_metafile
        if self.icon_xext is not None:
            s.IconXext = self.icon_xext
        if self.icon_yext is not None:
            s.IconYext = self.icon_yext
        if self.inner_ocx is not None:
            s.InnerOCX = self.inner_ocx
        if self.path is not None:
            s.Path = self.path
        if self.type is not None:
            s.type = self.type


class HParaShapeSet(HasHSet, Protocol):
    """HParameterSet.HParaShape 의 셋 Protocol."""

    AlignType: int
    AutoSpaceEAsianEng: int
    AutoSpaceEAsianNum: int
    BorderConnect: int
    BorderOffsetBottom: int
    BorderOffsetLeft: int
    BorderOffsetRight: int
    BorderOffsetTop: int
    BorderText: int
    BreakLatinWord: int
    BreakNonLatinWord: int
    BulletID: int
    Checked: int
    Condense: int
    FontLineHeight: int
    HeadingType: int
    Indentation: int
    KeepLinesTogether: int
    KeepWithNext: int
    LeftMargin: int
    Level: int
    LineSpacing: int
    LineSpacingType: int
    LineWrap: int
    NextSpacing: int
    NumberingID: int
    PagebreakBefore: int
    PrevSpacing: int
    RightMargin: int
    SnapToGrid: int
    SuppressLineNum: int
    TailType: int
    TextAlignment: int
    TextDir: int
    WidowOrphan: int


@dataclass
class ParaShape(ParameterAction):
    """문단 모양을 설정한다."""

    action_id: ClassVar[str] = "ParaShape"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HParaShape"
    align_type: int | None = None
    auto_space_e_asian_eng: int | None = None
    auto_space_e_asian_num: int | None = None
    border_connect: int | None = None
    border_offset_bottom: int | None = None
    border_offset_left: int | None = None
    border_offset_right: int | None = None
    border_offset_top: int | None = None
    border_text: int | None = None
    break_latin_word: int | None = None
    break_non_latin_word: int | None = None
    bullet_id: int | None = None
    checked: int | None = None
    condense: int | None = None
    font_line_height: int | None = None
    heading_type: int | None = None
    indentation: int | None = None
    keep_lines_together: int | None = None
    keep_with_next: int | None = None
    left_margin: int | None = None
    level: int | None = None
    line_spacing: int | None = None
    line_spacing_type: int | None = None
    line_wrap: int | None = None
    next_spacing: int | None = None
    numbering_id: int | None = None
    pagebreak_before: int | None = None
    prev_spacing: int | None = None
    right_margin: int | None = None
    snap_to_grid: int | None = None
    suppress_line_num: int | None = None
    tail_type: int | None = None
    text_alignment: int | None = None
    text_dir: int | None = None
    widow_orphan: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HParaShapeSet", pset)
        if self.align_type is not None:
            s.AlignType = self.align_type
        if self.auto_space_e_asian_eng is not None:
            s.AutoSpaceEAsianEng = self.auto_space_e_asian_eng
        if self.auto_space_e_asian_num is not None:
            s.AutoSpaceEAsianNum = self.auto_space_e_asian_num
        if self.border_connect is not None:
            s.BorderConnect = self.border_connect
        if self.border_offset_bottom is not None:
            s.BorderOffsetBottom = self.border_offset_bottom
        if self.border_offset_left is not None:
            s.BorderOffsetLeft = self.border_offset_left
        if self.border_offset_right is not None:
            s.BorderOffsetRight = self.border_offset_right
        if self.border_offset_top is not None:
            s.BorderOffsetTop = self.border_offset_top
        if self.border_text is not None:
            s.BorderText = self.border_text
        if self.break_latin_word is not None:
            s.BreakLatinWord = self.break_latin_word
        if self.break_non_latin_word is not None:
            s.BreakNonLatinWord = self.break_non_latin_word
        if self.bullet_id is not None:
            s.BulletID = self.bullet_id
        if self.checked is not None:
            s.Checked = self.checked
        if self.condense is not None:
            s.Condense = self.condense
        if self.font_line_height is not None:
            s.FontLineHeight = self.font_line_height
        if self.heading_type is not None:
            s.HeadingType = self.heading_type
        if self.indentation is not None:
            s.Indentation = self.indentation
        if self.keep_lines_together is not None:
            s.KeepLinesTogether = self.keep_lines_together
        if self.keep_with_next is not None:
            s.KeepWithNext = self.keep_with_next
        if self.left_margin is not None:
            s.LeftMargin = self.left_margin
        if self.level is not None:
            s.Level = self.level
        if self.line_spacing is not None:
            s.LineSpacing = self.line_spacing
        if self.line_spacing_type is not None:
            s.LineSpacingType = self.line_spacing_type
        if self.line_wrap is not None:
            s.LineWrap = self.line_wrap
        if self.next_spacing is not None:
            s.NextSpacing = self.next_spacing
        if self.numbering_id is not None:
            s.NumberingID = self.numbering_id
        if self.pagebreak_before is not None:
            s.PagebreakBefore = self.pagebreak_before
        if self.prev_spacing is not None:
            s.PrevSpacing = self.prev_spacing
        if self.right_margin is not None:
            s.RightMargin = self.right_margin
        if self.snap_to_grid is not None:
            s.SnapToGrid = self.snap_to_grid
        if self.suppress_line_num is not None:
            s.SuppressLineNum = self.suppress_line_num
        if self.tail_type is not None:
            s.TailType = self.tail_type
        if self.text_alignment is not None:
            s.TextAlignment = self.text_alignment
        if self.text_dir is not None:
            s.TextDir = self.text_dir
        if self.widow_orphan is not None:
            s.WidowOrphan = self.widow_orphan
