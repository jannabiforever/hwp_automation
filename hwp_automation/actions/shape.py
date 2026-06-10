"""개체(도형/그림/표 등) 관련 액션."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar, Protocol, cast

from .._com import HasHSet
from .base import ParameterAction


class HShapeCopyPasteSet(HasHSet, Protocol):
    """HParameterSet.HShapeCopyPaste 의 셋 Protocol."""

    CellAttr: int
    CellBorder: int
    CellFill: int
    TypeBodyAndCellOnly: int
    type: int


@dataclass
class ShapeCopyPaste(ParameterAction):
    """개체를 복사/붙여넣기 할 때 셀 속성 등 적용 범위를 설정한다."""

    action_id: ClassVar[str] = "ShapeCopyPaste"
    set_name: ClassVar[str] = "HShapeCopyPaste"
    cell_attr: int | None = None
    cell_border: int | None = None
    cell_fill: int | None = None
    type_body_and_cell_only: int | None = None
    type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HShapeCopyPasteSet", pset)
        if self.cell_attr is not None:
            s.CellAttr = self.cell_attr
        if self.cell_border is not None:
            s.CellBorder = self.cell_border
        if self.cell_fill is not None:
            s.CellFill = self.cell_fill
        if self.type_body_and_cell_only is not None:
            s.TypeBodyAndCellOnly = self.type_body_and_cell_only
        if self.type is not None:
            s.type = self.type


class HShapeGuideLineSet(HasHSet, Protocol):
    """HParameterSet.HShapeGuideLine 의 셋 Protocol."""

    BaseLineHorz: int
    BaseLineVert: int
    CoordInfo: int
    Line: int
    Magnet: int
    Method: int
    ShowBaseLine: int
    Tooltip: int
    TooltipSizeInfo: int
    show: int


@dataclass
class ShapeGuideLine(ParameterAction):
    """개체 안내선(가이드라인) 표시·동작을 설정한다."""

    action_id: ClassVar[str] = (
        "ShapeGuideLine"  # TODO: 미검증 — 공식 문서에 없음, CreateAction 프로브 필요
    )
    set_name: ClassVar[str] = "HShapeGuideLine"
    base_line_horz: int | None = None
    base_line_vert: int | None = None
    coord_info: int | None = None
    line: int | None = None
    magnet: int | None = None
    method: int | None = None
    show_base_line: int | None = None
    tooltip: int | None = None
    tooltip_size_info: int | None = None
    show: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HShapeGuideLineSet", pset)
        if self.base_line_horz is not None:
            s.BaseLineHorz = self.base_line_horz
        if self.base_line_vert is not None:
            s.BaseLineVert = self.base_line_vert
        if self.coord_info is not None:
            s.CoordInfo = self.coord_info
        if self.line is not None:
            s.Line = self.line
        if self.magnet is not None:
            s.Magnet = self.magnet
        if self.method is not None:
            s.Method = self.method
        if self.show_base_line is not None:
            s.ShowBaseLine = self.show_base_line
        if self.tooltip is not None:
            s.Tooltip = self.tooltip
        if self.tooltip_size_info is not None:
            s.TooltipSizeInfo = self.tooltip_size_info
        if self.show is not None:
            s.show = self.show


class HShapeObjCommentSet(HasHSet, Protocol):
    """HParameterSet.HShapeObjComment 의 셋 Protocol."""

    EditShapeObjCommentFlag: int
    EditShapeObjCommentStr: str


@dataclass
class ShapeObjComment(ParameterAction):
    """개체에 달린 메모(주석)를 편집한다."""

    action_id: ClassVar[str] = "ShapeObjComment"
    set_name: ClassVar[str] = "HShapeObjComment"
    edit_shape_obj_comment_flag: int | None = None
    edit_shape_obj_comment_str: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HShapeObjCommentSet", pset)
        if self.edit_shape_obj_comment_flag is not None:
            s.EditShapeObjCommentFlag = self.edit_shape_obj_comment_flag
        if self.edit_shape_obj_comment_str is not None:
            s.EditShapeObjCommentStr = self.edit_shape_obj_comment_str


class HShapeObjSaveAsPictureSet(HasHSet, Protocol):
    """HParameterSet.HShapeObjSaveAsPicture 의 셋 Protocol."""

    Ext: str
    Path: str


@dataclass
class ShapeObjSaveAsPicture(ParameterAction):
    """개체를 그림 파일로 저장한다."""

    action_id: ClassVar[str] = "ShapeObjSaveAsPicture"
    set_name: ClassVar[str] = "HShapeObjSaveAsPicture"
    ext: str | None = None
    path: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HShapeObjSaveAsPictureSet", pset)
        if self.ext is not None:
            s.Ext = self.ext
        if self.path is not None:
            s.Path = self.path


class HShapeObjectSet(HasHSet, Protocol):
    """HParameterSet.HShapeObject 의 셋 Protocol."""

    AdjustPrevObjAttr: int
    AdjustSelection: int
    AdjustTextbox: int
    AffectsLine: int
    AllowOverlap: int
    ApplyTo: int
    BaseUnit: int
    CellMarginBottom: int
    CellMarginLeft: int
    CellMarginRight: int
    CellMarginTop: int
    CellSpacing: int
    ChangedShapeID: int
    Color: int
    EqFontName: str
    FlowWithText: int
    Height: int
    HeightRelTo: int
    HoldAnchorObj: int
    HorzAlign: int
    HorzOffset: int
    HorzRelTo: int
    LayoutHeight: int
    LayoutWidth: int
    LineMode: int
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
    Version: str
    VertAlign: int
    VertOffset: int
    VertRelTo: int
    VisualString: str
    Width: int
    WidthRelTo: int
    string: str


@dataclass
class ShapeObject(ParameterAction):
    """개체의 위치·크기·배치 등 속성을 설정한다.

    동일 셋을 쓰는 다른 액션: ShapeObjDialog, ShapeObjAttrDialog, PictureInsertDialog,
    EquationPropertyDialog, FormObjectPropertyDialog, DrawObjCreatorLine,
    DrawObjCreatorRectangle, DrawObjCreatorEllipse
    """

    action_id: ClassVar[str] = (
        "TablePropertyDialog"  # 공식 문서 확인 (ActionObject.pdf)
    )
    set_name: ClassVar[str] = "HShapeObject"
    adjust_prev_obj_attr: int | None = None
    adjust_selection: int | None = None
    adjust_textbox: int | None = None
    affects_line: int | None = None
    allow_overlap: int | None = None
    apply_to: int | None = None
    base_unit: int | None = None
    cell_margin_bottom: int | None = None
    cell_margin_left: int | None = None
    cell_margin_right: int | None = None
    cell_margin_top: int | None = None
    cell_spacing: int | None = None
    changed_shape_id: int | None = None
    color: int | None = None
    eq_font_name: str | None = None
    flow_with_text: int | None = None
    height: int | None = None
    height_rel_to: int | None = None
    hold_anchor_obj: int | None = None
    horz_align: int | None = None
    horz_offset: int | None = None
    horz_rel_to: int | None = None
    layout_height: int | None = None
    layout_width: int | None = None
    line_mode: int | None = None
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
    version: str | None = None
    vert_align: int | None = None
    vert_offset: int | None = None
    vert_rel_to: int | None = None
    visual_string: str | None = None
    width: int | None = None
    width_rel_to: int | None = None
    string: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HShapeObjectSet", pset)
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
        if self.apply_to is not None:
            s.ApplyTo = self.apply_to
        if self.base_unit is not None:
            s.BaseUnit = self.base_unit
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
        if self.changed_shape_id is not None:
            s.ChangedShapeID = self.changed_shape_id
        if self.color is not None:
            s.Color = self.color
        if self.eq_font_name is not None:
            s.EqFontName = self.eq_font_name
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
        if self.line_mode is not None:
            s.LineMode = self.line_mode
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
        if self.version is not None:
            s.Version = self.version
        if self.vert_align is not None:
            s.VertAlign = self.vert_align
        if self.vert_offset is not None:
            s.VertOffset = self.vert_offset
        if self.vert_rel_to is not None:
            s.VertRelTo = self.vert_rel_to
        if self.visual_string is not None:
            s.VisualString = self.visual_string
        if self.width is not None:
            s.Width = self.width
        if self.width_rel_to is not None:
            s.WidthRelTo = self.width_rel_to
        if self.string is not None:
            s.string = self.string


class HShapeObjectCopyPasteSet(HasHSet, Protocol):
    """HParameterSet.HShapeObjectCopyPaste 의 셋 Protocol."""

    ShapeObjectFill: int
    ShapeObjectLine: int
    ShapeObjectPicEffect: int
    ShapeObjectShadow: int
    ShapeObjectSize: int
    type: int


@dataclass
class ShapeObjectCopyPaste(ParameterAction):
    """개체를 복사/붙여넣기 할 때 채우기·선 등 적용 속성을 설정한다.

    TODO: 미검증 — 공식 문서에 없음, CreateAction 프로브 필요.
    """

    action_id: ClassVar[str] = "ShapeObjectCopyPaste"
    set_name: ClassVar[str] = "HShapeObjectCopyPaste"
    shape_object_fill: int | None = None
    shape_object_line: int | None = None
    shape_object_pic_effect: int | None = None
    shape_object_shadow: int | None = None
    shape_object_size: int | None = None
    type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HShapeObjectCopyPasteSet", pset)
        if self.shape_object_fill is not None:
            s.ShapeObjectFill = self.shape_object_fill
        if self.shape_object_line is not None:
            s.ShapeObjectLine = self.shape_object_line
        if self.shape_object_pic_effect is not None:
            s.ShapeObjectPicEffect = self.shape_object_pic_effect
        if self.shape_object_shadow is not None:
            s.ShapeObjectShadow = self.shape_object_shadow
        if self.shape_object_size is not None:
            s.ShapeObjectSize = self.shape_object_size
        if self.type is not None:
            s.type = self.type
