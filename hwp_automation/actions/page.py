"""쪽(페이지) 관련 액션."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar, Protocol, cast

from .._com import HasHSet
from .base import ParameterAction


class HPageBorderFillSet(HasHSet, Protocol):
    """HParameterSet.HPageBorderFill 의 셋 Protocol."""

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
    FillArea: int
    FooterInside: int
    HeaderInside: int
    OffsetBottom: int
    OffsetLeft: int
    OffsetRight: int
    OffsetTop: int
    ShadeFaceColorIncDec: int
    Shadow: int
    SlashFlag: int
    TextBorder: int


@dataclass
class PageBorderFill(ParameterAction):
    """쪽 테두리/배경을 설정한다."""

    action_id: ClassVar[str] = "PageBorderFill"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HPageBorderFill"
    back_slash_flag: int | None = None
    border_color_bottom: int | None = None
    border_color_right: int | None = None
    border_color_top: int | None = None
    border_corlor_left: int | None = None
    border_fill_3d: int | None = None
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
    fill_area: int | None = None
    footer_inside: int | None = None
    header_inside: int | None = None
    offset_bottom: int | None = None
    offset_left: int | None = None
    offset_right: int | None = None
    offset_top: int | None = None
    shade_face_color_inc_dec: int | None = None
    shadow: int | None = None
    slash_flag: int | None = None
    text_border: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HPageBorderFillSet", pset)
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
        if self.border_fill_3d is not None:
            s.BorderFill3D = self.border_fill_3d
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
        if self.fill_area is not None:
            s.FillArea = self.fill_area
        if self.footer_inside is not None:
            s.FooterInside = self.footer_inside
        if self.header_inside is not None:
            s.HeaderInside = self.header_inside
        if self.offset_bottom is not None:
            s.OffsetBottom = self.offset_bottom
        if self.offset_left is not None:
            s.OffsetLeft = self.offset_left
        if self.offset_right is not None:
            s.OffsetRight = self.offset_right
        if self.offset_top is not None:
            s.OffsetTop = self.offset_top
        if self.shade_face_color_inc_dec is not None:
            s.ShadeFaceColorIncDec = self.shade_face_color_inc_dec
        if self.shadow is not None:
            s.Shadow = self.shadow
        if self.slash_flag is not None:
            s.SlashFlag = self.slash_flag
        if self.text_border is not None:
            s.TextBorder = self.text_border


class HPageDefSet(HasHSet, Protocol):
    """HParameterSet.HPageDef 의 셋 Protocol."""

    BottomMargin: int
    FooterLen: int
    GutterLen: int
    GutterType: int
    HeaderLen: int
    Landscape: int
    LeftMargin: int
    PaperHeight: int
    PaperWidth: int
    RightMargin: int
    TopMargin: int


@dataclass
class PageDef(ParameterAction):
    """용지 크기·여백·방향 등 쪽 정의를 설정한다."""

    action_id: ClassVar[str] = "PageDef"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HPageDef"
    bottom_margin: int | None = None
    footer_len: int | None = None
    gutter_len: int | None = None
    gutter_type: int | None = None
    header_len: int | None = None
    landscape: int | None = None
    left_margin: int | None = None
    paper_height: int | None = None
    paper_width: int | None = None
    right_margin: int | None = None
    top_margin: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HPageDefSet", pset)
        if self.bottom_margin is not None:
            s.BottomMargin = self.bottom_margin
        if self.footer_len is not None:
            s.FooterLen = self.footer_len
        if self.gutter_len is not None:
            s.GutterLen = self.gutter_len
        if self.gutter_type is not None:
            s.GutterType = self.gutter_type
        if self.header_len is not None:
            s.HeaderLen = self.header_len
        if self.landscape is not None:
            s.Landscape = self.landscape
        if self.left_margin is not None:
            s.LeftMargin = self.left_margin
        if self.paper_height is not None:
            s.PaperHeight = self.paper_height
        if self.paper_width is not None:
            s.PaperWidth = self.paper_width
        if self.right_margin is not None:
            s.RightMargin = self.right_margin
        if self.top_margin is not None:
            s.TopMargin = self.top_margin


class HPageHidingSet(HasHSet, Protocol):
    """HParameterSet.HPageHiding 의 셋 Protocol."""

    Fields: int


@dataclass
class PageHiding(ParameterAction):
    """머리말·꼬리말·쪽 번호 등의 감추기 항목을 설정한다."""

    action_id: ClassVar[str] = "PageHiding"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HPageHiding"
    fields: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HPageHidingSet", pset)
        if self.fields is not None:
            s.Fields = self.fields


class HPageNumCtrlSet(HasHSet, Protocol):
    """HParameterSet.HPageNumCtrl 의 셋 Protocol."""

    PageStartsOn: int


@dataclass
class PageNumCtrl(ParameterAction):
    """새 쪽 번호의 시작 쪽(홀/짝)을 설정한다."""

    action_id: ClassVar[str] = "PageNumCtrl"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HPageNumCtrl"
    page_starts_on: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HPageNumCtrlSet", pset)
        if self.page_starts_on is not None:
            s.PageStartsOn = self.page_starts_on


class HPageNumPosSet(HasHSet, Protocol):
    """HParameterSet.HPageNumPos 의 셋 Protocol."""

    DrawPos: int
    NewNumber: int
    NumberFormat: int
    PrefixChar: int
    SideChar: int
    SuffixChar: int
    UserChar: int


@dataclass
class PageNumPos(ParameterAction):
    """쪽 번호의 위치·형식·시작 번호 등을 설정한다."""

    action_id: ClassVar[str] = "PageNumPos"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HPageNumPos"
    draw_pos: int | None = None
    new_number: int | None = None
    number_format: int | None = None
    prefix_char: int | None = None
    side_char: int | None = None
    suffix_char: int | None = None
    user_char: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HPageNumPosSet", pset)
        if self.draw_pos is not None:
            s.DrawPos = self.draw_pos
        if self.new_number is not None:
            s.NewNumber = self.new_number
        if self.number_format is not None:
            s.NumberFormat = self.number_format
        if self.prefix_char is not None:
            s.PrefixChar = self.prefix_char
        if self.side_char is not None:
            s.SideChar = self.side_char
        if self.suffix_char is not None:
            s.SuffixChar = self.suffix_char
        if self.user_char is not None:
            s.UserChar = self.user_char
