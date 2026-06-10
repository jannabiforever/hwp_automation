"""표 관련 액션."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar, Protocol, cast

from .._com import HasHSet
from .base import ParameterAction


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

    action_id: ClassVar[str] = "TableCreate"  # 공식 문서 확인 (ActionObject.pdf)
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
    """표의 행 또는 열을 삭제한다.

    동일 셋을 쓰는 다른 액션: TableDeleteRow, TableDeleteColumn, TableSubtractRow
    """

    action_id: ClassVar[str] = (
        "TableDeleteRowColumn"  # 공식 문서 확인 (ActionObject.pdf)
    )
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

    action_id: ClassVar[str] = "TableDrawPen"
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
    """표에 행 또는 열을 삽입한다.

    동일 셋을 쓰는 다른 액션: TableInsertLeftColumn, TableInsertRightColumn,
    TableInsertUpperRow, TableInsertLowerRow, TableAppendRow
    """

    action_id: ClassVar[str] = (
        "TableInsertRowColumn"  # 공식 문서 확인 (ActionObject.pdf)
    )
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

    action_id: ClassVar[str] = "TableSplitCell"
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

    action_id: ClassVar[str] = "TableStringToTable"  # 공식 문서 확인 (ActionObject.pdf)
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

    action_id: ClassVar[str] = "TableSwap"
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

    action_id: ClassVar[str] = "TableTableToString"  # 공식 문서 확인 (ActionObject.pdf)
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

    action_id: ClassVar[str] = "TableTemplate"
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
    """표 크기를 부모 영역에 맞춰 조정한다.

    TODO: 미검증 — 공식 문서에 없음, CreateAction 프로브 필요.
    """

    action_id: ClassVar[str] = "Table_AdjustSize"
    set_name: ClassVar[str] = "HTable_AdjustSize"
    width_rel_to: int | None = None
    is_forced_parent_fit: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HTable_AdjustSizeSet", pset)
        if self.width_rel_to is not None:
            s.WidthRelTo = self.width_rel_to
        if self.is_forced_parent_fit is not None:
            s.isForcedParentFit = self.is_forced_parent_fit
