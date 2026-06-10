"""표 관련 액션."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar, Protocol, cast

from .._com import HasHSet
from .base import ParameterAction


class HTableSet(HasHSet, Protocol):
    """HParameterSet.HTable 의 셋 Protocol."""

    AdjustPrevObjAttr: int
    AdjustSelection: int
    AdjustTextbox: int
    AffectsLine: int
    AllowOverlap: int
    CellMarginBottom: int
    CellMarginLeft: int
    CellMarginRight: int
    CellMarginTop: int
    CellSpacing: int
    FlowWithText: int
    Height: int
    HeightRelTo: int
    HoldAnchorObj: int
    HorzAlign: int
    HorzOffset: int
    HorzRelTo: int
    LayoutHeight: int
    LayoutWidth: int
    Lock: int
    NumberingType: int
    OutsideMarginBottom: int
    OutsideMarginLeft: int
    OutsideMarginRight: int
    OutsideMarginTop: int
    PageBreak: int
    PageNumber: int
    ProtectSize: int
    RepeatHeader: int
    TextFlow: int
    TextWrap: int
    TreatAsChar: int
    VertAlign: int
    VertOffset: int
    VertRelTo: int
    Width: int
    WidthRelTo: int


@dataclass
class Table(ParameterAction):
    """표 개체 속성을 설정한다."""

    action_id: ClassVar[str] = "Table"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HTable"
    adjust_prev_obj_attr: int | None = None
    adjust_selection: int | None = None
    adjust_textbox: int | None = None
    affects_line: int | None = None
    allow_overlap: int | None = None
    cell_margin_bottom: int | None = None
    cell_margin_left: int | None = None
    cell_margin_right: int | None = None
    cell_margin_top: int | None = None
    cell_spacing: int | None = None
    flow_with_text: int | None = None
    height: int | None = None
    height_rel_to: int | None = None
    hold_anchor_obj: int | None = None
    horz_align: int | None = None
    horz_offset: int | None = None
    horz_rel_to: int | None = None
    layout_height: int | None = None
    layout_width: int | None = None
    lock: int | None = None
    numbering_type: int | None = None
    outside_margin_bottom: int | None = None
    outside_margin_left: int | None = None
    outside_margin_right: int | None = None
    outside_margin_top: int | None = None
    page_break: int | None = None
    page_number: int | None = None
    protect_size: int | None = None
    repeat_header: int | None = None
    text_flow: int | None = None
    text_wrap: int | None = None
    treat_as_char: int | None = None
    vert_align: int | None = None
    vert_offset: int | None = None
    vert_rel_to: int | None = None
    width: int | None = None
    width_rel_to: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HTableSet", pset)
        if self.adjust_prev_obj_attr is not None:
            s.AdjustPrevObjAttr = self.adjust_prev_obj_attr
        if self.adjust_selection is not None:
            s.AdjustSelection = self.adjust_selection
        if self.adjust_textbox is not None:
            s.AdjustTextbox = self.adjust_textbox
        if self.affects_line is not None:
            s.AffectsLine = self.affects_line
        if self.allow_overlap is not None:
            s.AllowOverlap = self.allow_overlap
        if self.cell_margin_bottom is not None:
            s.CellMarginBottom = self.cell_margin_bottom
        if self.cell_margin_left is not None:
            s.CellMarginLeft = self.cell_margin_left
        if self.cell_margin_right is not None:
            s.CellMarginRight = self.cell_margin_right
        if self.cell_margin_top is not None:
            s.CellMarginTop = self.cell_margin_top
        if self.cell_spacing is not None:
            s.CellSpacing = self.cell_spacing
        if self.flow_with_text is not None:
            s.FlowWithText = self.flow_with_text
        if self.height is not None:
            s.Height = self.height
        if self.height_rel_to is not None:
            s.HeightRelTo = self.height_rel_to
        if self.hold_anchor_obj is not None:
            s.HoldAnchorObj = self.hold_anchor_obj
        if self.horz_align is not None:
            s.HorzAlign = self.horz_align
        if self.horz_offset is not None:
            s.HorzOffset = self.horz_offset
        if self.horz_rel_to is not None:
            s.HorzRelTo = self.horz_rel_to
        if self.layout_height is not None:
            s.LayoutHeight = self.layout_height
        if self.layout_width is not None:
            s.LayoutWidth = self.layout_width
        if self.lock is not None:
            s.Lock = self.lock
        if self.numbering_type is not None:
            s.NumberingType = self.numbering_type
        if self.outside_margin_bottom is not None:
            s.OutsideMarginBottom = self.outside_margin_bottom
        if self.outside_margin_left is not None:
            s.OutsideMarginLeft = self.outside_margin_left
        if self.outside_margin_right is not None:
            s.OutsideMarginRight = self.outside_margin_right
        if self.outside_margin_top is not None:
            s.OutsideMarginTop = self.outside_margin_top
        if self.page_break is not None:
            s.PageBreak = self.page_break
        if self.page_number is not None:
            s.PageNumber = self.page_number
        if self.protect_size is not None:
            s.ProtectSize = self.protect_size
        if self.repeat_header is not None:
            s.RepeatHeader = self.repeat_header
        if self.text_flow is not None:
            s.TextFlow = self.text_flow
        if self.text_wrap is not None:
            s.TextWrap = self.text_wrap
        if self.treat_as_char is not None:
            s.TreatAsChar = self.treat_as_char
        if self.vert_align is not None:
            s.VertAlign = self.vert_align
        if self.vert_offset is not None:
            s.VertOffset = self.vert_offset
        if self.vert_rel_to is not None:
            s.VertRelTo = self.vert_rel_to
        if self.width is not None:
            s.Width = self.width
        if self.width_rel_to is not None:
            s.WidthRelTo = self.width_rel_to


class HTableBorderFillSet(HasHSet, Protocol):
    """HParameterSet.HTableBorderFill 의 셋 Protocol."""

    BorderApplyTo: int


@dataclass
class TableBorderFill(ParameterAction):
    """표 테두리/배경 적용 대상을 설정한다."""

    action_id: ClassVar[str] = "TableBorderFill"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HTableBorderFill"
    border_apply_to: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HTableBorderFillSet", pset)
        if self.border_apply_to is not None:
            s.BorderApplyTo = self.border_apply_to


class HTableChartInfoSet(HasHSet, Protocol):
    """HParameterSet.HTableChartInfo 의 셋 Protocol."""

    CtrlID: int
    EndCol: int
    EndRow: int
    NextCtrlID: int
    StartCol: int
    StartRow: int


@dataclass
class TableChartInfo(ParameterAction):
    """표 데이터로 차트를 만들 범위를 설정한다."""

    action_id: ClassVar[str] = "TableChartInfo"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HTableChartInfo"
    ctrl_id: int | None = None
    end_col: int | None = None
    end_row: int | None = None
    next_ctrl_id: int | None = None
    start_col: int | None = None
    start_row: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HTableChartInfoSet", pset)
        if self.ctrl_id is not None:
            s.CtrlID = self.ctrl_id
        if self.end_col is not None:
            s.EndCol = self.end_col
        if self.end_row is not None:
            s.EndRow = self.end_row
        if self.next_ctrl_id is not None:
            s.NextCtrlID = self.next_ctrl_id
        if self.start_col is not None:
            s.StartCol = self.start_col
        if self.start_row is not None:
            s.StartRow = self.start_row


class HTableCreationSet(HasHSet, Protocol):
    """HParameterSet.HTableCreation 의 셋 Protocol."""

    Cols: int
    CreateMouseDrag: int
    HeightType: int
    HeightValue: int
    Rows: int
    TableTemplateValue: int
    TextSelect: int
    WidthType: int
    WidthValue: int


@dataclass
class TableCreation(ParameterAction):
    """지정한 행/열 크기로 표를 생성한다."""

    action_id: ClassVar[str] = "TableCreation"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HTableCreation"
    cols: int | None = None
    create_mouse_drag: int | None = None
    height_type: int | None = None
    height_value: int | None = None
    rows: int | None = None
    table_template_value: int | None = None
    text_select: int | None = None
    width_type: int | None = None
    width_value: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HTableCreationSet", pset)
        if self.cols is not None:
            s.Cols = self.cols
        if self.create_mouse_drag is not None:
            s.CreateMouseDrag = self.create_mouse_drag
        if self.height_type is not None:
            s.HeightType = self.height_type
        if self.height_value is not None:
            s.HeightValue = self.height_value
        if self.rows is not None:
            s.Rows = self.rows
        if self.table_template_value is not None:
            s.TableTemplateValue = self.table_template_value
        if self.text_select is not None:
            s.TextSelect = self.text_select
        if self.width_type is not None:
            s.WidthType = self.width_type
        if self.width_value is not None:
            s.WidthValue = self.width_value


class HTableDeleteLineSet(HasHSet, Protocol):
    """HParameterSet.HTableDeleteLine 의 셋 Protocol."""

    type: int


@dataclass
class TableDeleteLine(ParameterAction):
    """표의 행 또는 열을 삭제한다."""

    action_id: ClassVar[str] = "TableDeleteLine"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HTableDeleteLine"
    type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HTableDeleteLineSet", pset)
        if self.type is not None:
            s.type = self.type


class HTableDrawPenSet(HasHSet, Protocol):
    """HParameterSet.HTableDrawPen 의 셋 Protocol."""

    Color: int
    Width: int
    style: int


@dataclass
class TableDrawPen(ParameterAction):
    """표 그리기 펜의 색/굵기/선 종류를 설정한다."""

    action_id: ClassVar[str] = "TableDrawPen"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HTableDrawPen"
    color: int | None = None
    width: int | None = None
    style: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HTableDrawPenSet", pset)
        if self.color is not None:
            s.Color = self.color
        if self.width is not None:
            s.Width = self.width
        if self.style is not None:
            s.style = self.style


class HTableInsertLineSet(HasHSet, Protocol):
    """HParameterSet.HTableInsertLine 의 셋 Protocol."""

    Count: int
    Side: int


@dataclass
class TableInsertLine(ParameterAction):
    """표에 행 또는 열을 삽입한다."""

    action_id: ClassVar[str] = "TableInsertLine"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HTableInsertLine"
    count: int | None = None
    side: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HTableInsertLineSet", pset)
        if self.count is not None:
            s.Count = self.count
        if self.side is not None:
            s.Side = self.side


class HTableSplitCellSet(HasHSet, Protocol):
    """HParameterSet.HTableSplitCell 의 셋 Protocol."""

    Cols: int
    DistributeHeight: int
    Merge: int
    Mode2: int
    Rows: int


@dataclass
class TableSplitCell(ParameterAction):
    """셀을 지정한 행/열로 분할한다."""

    action_id: ClassVar[str] = "TableSplitCell"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HTableSplitCell"
    cols: int | None = None
    distribute_height: int | None = None
    merge: int | None = None
    mode2: int | None = None
    rows: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HTableSplitCellSet", pset)
        if self.cols is not None:
            s.Cols = self.cols
        if self.distribute_height is not None:
            s.DistributeHeight = self.distribute_height
        if self.merge is not None:
            s.Merge = self.merge
        if self.mode2 is not None:
            s.Mode2 = self.mode2
        if self.rows is not None:
            s.Rows = self.rows


class HTableStrToTblSet(HasHSet, Protocol):
    """HParameterSet.HTableStrToTbl 의 셋 Protocol."""

    AutoOrDefine: int
    DelimiterEtc: str
    DelimiterType: int
    KeepSeperator: int
    UserDefine: str


@dataclass
class TableStrToTbl(ParameterAction):
    """문자열을 표로 변환한다."""

    action_id: ClassVar[str] = "TableStrToTbl"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HTableStrToTbl"
    auto_or_define: int | None = None
    delimiter_etc: str | None = None
    delimiter_type: int | None = None
    keep_seperator: int | None = None
    user_define: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HTableStrToTblSet", pset)
        if self.auto_or_define is not None:
            s.AutoOrDefine = self.auto_or_define
        if self.delimiter_etc is not None:
            s.DelimiterEtc = self.delimiter_etc
        if self.delimiter_type is not None:
            s.DelimiterType = self.delimiter_type
        if self.keep_seperator is not None:
            s.KeepSeperator = self.keep_seperator
        if self.user_define is not None:
            s.UserDefine = self.user_define


class HTableSwapSet(HasHSet, Protocol):
    """HParameterSet.HTableSwap 의 셋 Protocol."""

    SwapMargin: int
    type: int


@dataclass
class TableSwap(ParameterAction):
    """표의 행 또는 열을 서로 맞바꾼다."""

    action_id: ClassVar[str] = "TableSwap"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HTableSwap"
    swap_margin: int | None = None
    type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HTableSwapSet", pset)
        if self.swap_margin is not None:
            s.SwapMargin = self.swap_margin
        if self.type is not None:
            s.type = self.type


class HTableTblToStrSet(HasHSet, Protocol):
    """HParameterSet.HTableTblToStr 의 셋 Protocol."""

    DelimiterType: int
    UserDefine: str


@dataclass
class TableTblToStr(ParameterAction):
    """표를 문자열로 변환한다."""

    action_id: ClassVar[str] = "TableTblToStr"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HTableTblToStr"
    delimiter_type: int | None = None
    user_define: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HTableTblToStrSet", pset)
        if self.delimiter_type is not None:
            s.DelimiterType = self.delimiter_type
        if self.user_define is not None:
            s.UserDefine = self.user_define


class HTableTemplateSet(HasHSet, Protocol):
    """HParameterSet.HTableTemplate 의 셋 Protocol."""

    ApplyTarget: int
    CreateMode: int
    Format: int
    ThemeColor: int
    filename: str


@dataclass
class TableTemplate(ParameterAction):
    """표 마당(서식)을 적용한다."""

    action_id: ClassVar[str] = "TableTemplate"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HTableTemplate"
    apply_target: int | None = None
    create_mode: int | None = None
    format: int | None = None
    theme_color: int | None = None
    filename: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HTableTemplateSet", pset)
        if self.apply_target is not None:
            s.ApplyTarget = self.apply_target
        if self.create_mode is not None:
            s.CreateMode = self.create_mode
        if self.format is not None:
            s.Format = self.format
        if self.theme_color is not None:
            s.ThemeColor = self.theme_color
        if self.filename is not None:
            s.filename = self.filename


class HTable_AdjustSizeSet(HasHSet, Protocol):
    """HParameterSet.HTable_AdjustSize 의 셋 Protocol."""

    WidthRelTo: int
    isForcedParentFit: int


@dataclass
class Table_AdjustSize(ParameterAction):
    """표 크기를 부모 영역에 맞춰 조정한다."""

    action_id: ClassVar[str] = "Table_AdjustSize"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HTable_AdjustSize"
    width_rel_to: int | None = None
    is_forced_parent_fit: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HTable_AdjustSizeSet", pset)
        if self.width_rel_to is not None:
            s.WidthRelTo = self.width_rel_to
        if self.is_forced_parent_fit is not None:
            s.isForcedParentFit = self.is_forced_parent_fit
