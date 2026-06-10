"""표 셀 관련 액션."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar, Protocol, cast

from .._com import HasHSet
from .base import ParameterAction


class HCellSet(HasHSet, Protocol):
    """HParameterSet.HCell 의 셋 Protocol."""

    Dirty: int
    Editable: int
    HasMargin: int
    Header: int
    Height: int
    LineWrap: int
    MarginBottom: int
    MarginLeft: int
    MarginRight: int
    MarginTop: int
    Protected: int
    TextDirection: int
    VertAlign: int
    Width: int


@dataclass
class Cell(ParameterAction):
    """표 셀 속성을 설정한다."""

    action_id: ClassVar[str] = "Cell"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HCell"
    dirty: int | None = None
    editable: int | None = None
    has_margin: int | None = None
    header: int | None = None
    height: int | None = None
    line_wrap: int | None = None
    margin_bottom: int | None = None
    margin_left: int | None = None
    margin_right: int | None = None
    margin_top: int | None = None
    protected: int | None = None
    text_direction: int | None = None
    vert_align: int | None = None
    width: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HCellSet", pset)
        if self.dirty is not None:
            s.Dirty = self.dirty
        if self.editable is not None:
            s.Editable = self.editable
        if self.has_margin is not None:
            s.HasMargin = self.has_margin
        if self.header is not None:
            s.Header = self.header
        if self.height is not None:
            s.Height = self.height
        if self.line_wrap is not None:
            s.LineWrap = self.line_wrap
        if self.margin_bottom is not None:
            s.MarginBottom = self.margin_bottom
        if self.margin_left is not None:
            s.MarginLeft = self.margin_left
        if self.margin_right is not None:
            s.MarginRight = self.margin_right
        if self.margin_top is not None:
            s.MarginTop = self.margin_top
        if self.protected is not None:
            s.Protected = self.protected
        if self.text_direction is not None:
            s.TextDirection = self.text_direction
        if self.vert_align is not None:
            s.VertAlign = self.vert_align
        if self.width is not None:
            s.Width = self.width


class HCellBorderFillSet(HasHSet, Protocol):
    """HParameterSet.HCellBorderFill 의 셋 Protocol."""

    ApplyBorderToEdge: int
    ApplyTo: int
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
    ColorHorz: int
    ColorVert: int
    CounterBackSlashFlag: int
    CounterSlashFlag: int
    CrookedSlashFlag: int
    CrookedSlashFlag1: int
    CrookedSlashFlag2: int
    DiagonalColor: int
    DiagonalType: int
    DiagonalWidth: int
    NoNeighborCell: int
    ShadeFaceColorIncDec: int
    Shadow: int
    SlashFlag: int
    TypeHorz: int
    TypeVert: int
    WidthHorz: int
    WidthVert: int


@dataclass
class CellBorderFill(ParameterAction):
    """표 셀의 테두리와 배경을 설정한다."""

    action_id: ClassVar[str] = "CellBorderFill"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HCellBorderFill"
    apply_border_to_edge: int | None = None
    apply_to: int | None = None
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
    color_horz: int | None = None
    color_vert: int | None = None
    counter_back_slash_flag: int | None = None
    counter_slash_flag: int | None = None
    crooked_slash_flag: int | None = None
    crooked_slash_flag1: int | None = None
    crooked_slash_flag2: int | None = None
    diagonal_color: int | None = None
    diagonal_type: int | None = None
    diagonal_width: int | None = None
    no_neighbor_cell: int | None = None
    shade_face_color_inc_dec: int | None = None
    shadow: int | None = None
    slash_flag: int | None = None
    type_horz: int | None = None
    type_vert: int | None = None
    width_horz: int | None = None
    width_vert: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HCellBorderFillSet", pset)
        if self.apply_border_to_edge is not None:
            s.ApplyBorderToEdge = self.apply_border_to_edge
        if self.apply_to is not None:
            s.ApplyTo = self.apply_to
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
        if self.color_horz is not None:
            s.ColorHorz = self.color_horz
        if self.color_vert is not None:
            s.ColorVert = self.color_vert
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
        if self.no_neighbor_cell is not None:
            s.NoNeighborCell = self.no_neighbor_cell
        if self.shade_face_color_inc_dec is not None:
            s.ShadeFaceColorIncDec = self.shade_face_color_inc_dec
        if self.shadow is not None:
            s.Shadow = self.shadow
        if self.slash_flag is not None:
            s.SlashFlag = self.slash_flag
        if self.type_horz is not None:
            s.TypeHorz = self.type_horz
        if self.type_vert is not None:
            s.TypeVert = self.type_vert
        if self.width_horz is not None:
            s.WidthHorz = self.width_horz
        if self.width_vert is not None:
            s.WidthVert = self.width_vert


class HCellRangeRowColSet(HasHSet, Protocol):
    """HParameterSet.HCellRangeRowCol 의 셋 Protocol."""

    EndCol: int
    EndRow: int
    StartCol: int
    StartRow: int


@dataclass
class CellRangeRowCol(ParameterAction):
    """표 셀 범위를 행/열 인덱스로 지정한다."""

    action_id: ClassVar[str] = "CellRangeRowCol"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HCellRangeRowCol"
    end_col: int | None = None
    end_row: int | None = None
    start_col: int | None = None
    start_row: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HCellRangeRowColSet", pset)
        if self.end_col is not None:
            s.EndCol = self.end_col
        if self.end_row is not None:
            s.EndRow = self.end_row
        if self.start_col is not None:
            s.StartCol = self.start_col
        if self.start_row is not None:
            s.StartRow = self.start_row
