"""그리기(그리기 개체) 액션."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar, Protocol, cast

from .._com import HasHSet
from .base import ParameterAction


class HDrawArcTypeSet(HasHSet, Protocol):
    """HParameterSet.HDrawArcType 의 셋 Protocol."""

    type: int


@dataclass
class DrawArcType(ParameterAction):
    """그리기 호 종류를 설정한다."""

    action_id: ClassVar[str] = "DrawArcType"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HDrawArcType"
    type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HDrawArcTypeSet", pset)
        if self.type is not None:
            s.type = self.type


class HDrawConnectLineSet(HasHSet, Protocol):
    """HParameterSet.HDrawConnectLine 의 셋 Protocol."""

    type: int


@dataclass
class DrawConnectLine(ParameterAction):
    """그리기 연결선 종류를 설정한다."""

    action_id: ClassVar[str] = "DrawConnectLine"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HDrawConnectLine"
    type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HDrawConnectLineSet", pset)
        if self.type is not None:
            s.type = self.type


class HDrawCoordInfoSet(HasHSet, Protocol):
    """HParameterSet.HDrawCoordInfo 의 셋 Protocol."""

    Count: int


@dataclass
class DrawCoordInfo(ParameterAction):
    """그리기 좌표 정보를 설정한다."""

    action_id: ClassVar[str] = "DrawCoordInfo"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HDrawCoordInfo"
    count: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HDrawCoordInfoSet", pset)
        if self.count is not None:
            s.Count = self.count


class HDrawCtrlHyperlinkSet(HasHSet, Protocol):
    """HParameterSet.HDrawCtrlHyperlink 의 셋 Protocol."""

    Command: str
    CommandOops: str


@dataclass
class DrawCtrlHyperlink(ParameterAction):
    """그리기 개체의 하이퍼링크를 설정한다."""

    action_id: ClassVar[str] = "DrawCtrlHyperlink"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HDrawCtrlHyperlink"
    command: str | None = None
    command_oops: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HDrawCtrlHyperlinkSet", pset)
        if self.command is not None:
            s.Command = self.command
        if self.command_oops is not None:
            s.CommandOops = self.command_oops


class HDrawEditDetailSet(HasHSet, Protocol):
    """HParameterSet.HDrawEditDetail 의 셋 Protocol."""

    Command: int
    PointX: int
    PointY: int
    index: int


@dataclass
class DrawEditDetail(ParameterAction):
    """그리기 개체의 세부 편집을 수행한다."""

    action_id: ClassVar[str] = "DrawEditDetail"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HDrawEditDetail"
    command: int | None = None
    point_x: int | None = None
    point_y: int | None = None
    index: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HDrawEditDetailSet", pset)
        if self.command is not None:
            s.Command = self.command
        if self.point_x is not None:
            s.PointX = self.point_x
        if self.point_y is not None:
            s.PointY = self.point_y
        if self.index is not None:
            s.index = self.index


class HDrawFillAttrSet(HasHSet, Protocol):
    """HParameterSet.HDrawFillAttr 의 셋 Protocol."""

    Brightness: int
    Contrast: int
    DrawFillImageType: int
    Embedded: int
    FileNameStr: str
    GradationAlpha: int
    GradationAngle: int
    GradationBrush: int
    GradationCenterX: int
    GradationCenterY: int
    GradationColorNum: int
    GradationStep: int
    GradationStepCenter: int
    GradationType: int
    ImageAlpha: int
    ImageBrush: int
    ImageCreateOnDrag: int
    InsideMarginBottom: int
    InsideMarginLeft: int
    InsideMarginRight: int
    InsideMarginTop: int
    OriginalSizeX: int
    OriginalSizeY: int
    PicEffectTo: int
    Reverse: int
    SkipBottom: int
    SkipLeft: int
    SkipRight: int
    SkipTop: int
    ToolbarColor: int
    WinBrushAlpha: int
    WinBrushFaceColor: int
    WinBrushFaceStyle: int
    WinBrushHatchColor: int
    WindowsBrush: int
    filename: str
    type: int


@dataclass
class DrawFillAttr(ParameterAction):
    """그리기 개체의 채우기 속성을 설정한다."""

    action_id: ClassVar[str] = "DrawFillAttr"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HDrawFillAttr"
    brightness: int | None = None
    contrast: int | None = None
    draw_fill_image_type: int | None = None
    embedded: int | None = None
    file_name_str: str | None = None
    gradation_alpha: int | None = None
    gradation_angle: int | None = None
    gradation_brush: int | None = None
    gradation_center_x: int | None = None
    gradation_center_y: int | None = None
    gradation_color_num: int | None = None
    gradation_step: int | None = None
    gradation_step_center: int | None = None
    gradation_type: int | None = None
    image_alpha: int | None = None
    image_brush: int | None = None
    image_create_on_drag: int | None = None
    inside_margin_bottom: int | None = None
    inside_margin_left: int | None = None
    inside_margin_right: int | None = None
    inside_margin_top: int | None = None
    original_size_x: int | None = None
    original_size_y: int | None = None
    pic_effect_to: int | None = None
    reverse: int | None = None
    skip_bottom: int | None = None
    skip_left: int | None = None
    skip_right: int | None = None
    skip_top: int | None = None
    toolbar_color: int | None = None
    win_brush_alpha: int | None = None
    win_brush_face_color: int | None = None
    win_brush_face_style: int | None = None
    win_brush_hatch_color: int | None = None
    windows_brush: int | None = None
    filename: str | None = None
    type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HDrawFillAttrSet", pset)
        if self.brightness is not None:
            s.Brightness = self.brightness
        if self.contrast is not None:
            s.Contrast = self.contrast
        if self.draw_fill_image_type is not None:
            s.DrawFillImageType = self.draw_fill_image_type
        if self.embedded is not None:
            s.Embedded = self.embedded
        if self.file_name_str is not None:
            s.FileNameStr = self.file_name_str
        if self.gradation_alpha is not None:
            s.GradationAlpha = self.gradation_alpha
        if self.gradation_angle is not None:
            s.GradationAngle = self.gradation_angle
        if self.gradation_brush is not None:
            s.GradationBrush = self.gradation_brush
        if self.gradation_center_x is not None:
            s.GradationCenterX = self.gradation_center_x
        if self.gradation_center_y is not None:
            s.GradationCenterY = self.gradation_center_y
        if self.gradation_color_num is not None:
            s.GradationColorNum = self.gradation_color_num
        if self.gradation_step is not None:
            s.GradationStep = self.gradation_step
        if self.gradation_step_center is not None:
            s.GradationStepCenter = self.gradation_step_center
        if self.gradation_type is not None:
            s.GradationType = self.gradation_type
        if self.image_alpha is not None:
            s.ImageAlpha = self.image_alpha
        if self.image_brush is not None:
            s.ImageBrush = self.image_brush
        if self.image_create_on_drag is not None:
            s.ImageCreateOnDrag = self.image_create_on_drag
        if self.inside_margin_bottom is not None:
            s.InsideMarginBottom = self.inside_margin_bottom
        if self.inside_margin_left is not None:
            s.InsideMarginLeft = self.inside_margin_left
        if self.inside_margin_right is not None:
            s.InsideMarginRight = self.inside_margin_right
        if self.inside_margin_top is not None:
            s.InsideMarginTop = self.inside_margin_top
        if self.original_size_x is not None:
            s.OriginalSizeX = self.original_size_x
        if self.original_size_y is not None:
            s.OriginalSizeY = self.original_size_y
        if self.pic_effect_to is not None:
            s.PicEffectTo = self.pic_effect_to
        if self.reverse is not None:
            s.Reverse = self.reverse
        if self.skip_bottom is not None:
            s.SkipBottom = self.skip_bottom
        if self.skip_left is not None:
            s.SkipLeft = self.skip_left
        if self.skip_right is not None:
            s.SkipRight = self.skip_right
        if self.skip_top is not None:
            s.SkipTop = self.skip_top
        if self.toolbar_color is not None:
            s.ToolbarColor = self.toolbar_color
        if self.win_brush_alpha is not None:
            s.WinBrushAlpha = self.win_brush_alpha
        if self.win_brush_face_color is not None:
            s.WinBrushFaceColor = self.win_brush_face_color
        if self.win_brush_face_style is not None:
            s.WinBrushFaceStyle = self.win_brush_face_style
        if self.win_brush_hatch_color is not None:
            s.WinBrushHatchColor = self.win_brush_hatch_color
        if self.windows_brush is not None:
            s.WindowsBrush = self.windows_brush
        if self.filename is not None:
            s.filename = self.filename
        if self.type is not None:
            s.type = self.type


class HDrawImageAttrSet(HasHSet, Protocol):
    """HParameterSet.HDrawImageAttr 의 셋 Protocol."""

    Brightness: int
    Contrast: int
    DrawFillImageType: int
    Embedded: int
    FileInfo: str
    FileNameStr: str
    GradationBrush: int
    ImageAdjustPrevObject: int
    ImageAdjustTableCell: int
    ImageAlphaEffect: int
    ImageAutoRotate: int
    ImageBrush: int
    ImageCreateOnDrag: int
    ImageCreateTreatAsChar: int
    ImageInsertFileNameInCaption: int
    ImageUseTextInPicture: int
    InsideMarginBottom: int
    InsideMarginLeft: int
    InsideMarginRight: int
    InsideMarginTop: int
    OriginalSizeX: int
    OriginalSizeY: int
    PicEffectTo: int
    Reverse: int
    SkipBottom: int
    SkipLeft: int
    SkipRight: int
    SkipTop: int
    WindowsBrush: int
    filename: str


@dataclass
class DrawImageAttr(ParameterAction):
    """그리기 그림 개체의 속성을 설정한다."""

    action_id: ClassVar[str] = "DrawImageAttr"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HDrawImageAttr"
    brightness: int | None = None
    contrast: int | None = None
    draw_fill_image_type: int | None = None
    embedded: int | None = None
    file_info: str | None = None
    file_name_str: str | None = None
    gradation_brush: int | None = None
    image_adjust_prev_object: int | None = None
    image_adjust_table_cell: int | None = None
    image_alpha_effect: int | None = None
    image_auto_rotate: int | None = None
    image_brush: int | None = None
    image_create_on_drag: int | None = None
    image_create_treat_as_char: int | None = None
    image_insert_file_name_in_caption: int | None = None
    image_use_text_in_picture: int | None = None
    inside_margin_bottom: int | None = None
    inside_margin_left: int | None = None
    inside_margin_right: int | None = None
    inside_margin_top: int | None = None
    original_size_x: int | None = None
    original_size_y: int | None = None
    pic_effect_to: int | None = None
    reverse: int | None = None
    skip_bottom: int | None = None
    skip_left: int | None = None
    skip_right: int | None = None
    skip_top: int | None = None
    windows_brush: int | None = None
    filename: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HDrawImageAttrSet", pset)
        if self.brightness is not None:
            s.Brightness = self.brightness
        if self.contrast is not None:
            s.Contrast = self.contrast
        if self.draw_fill_image_type is not None:
            s.DrawFillImageType = self.draw_fill_image_type
        if self.embedded is not None:
            s.Embedded = self.embedded
        if self.file_info is not None:
            s.FileInfo = self.file_info
        if self.file_name_str is not None:
            s.FileNameStr = self.file_name_str
        if self.gradation_brush is not None:
            s.GradationBrush = self.gradation_brush
        if self.image_adjust_prev_object is not None:
            s.ImageAdjustPrevObject = self.image_adjust_prev_object
        if self.image_adjust_table_cell is not None:
            s.ImageAdjustTableCell = self.image_adjust_table_cell
        if self.image_alpha_effect is not None:
            s.ImageAlphaEffect = self.image_alpha_effect
        if self.image_auto_rotate is not None:
            s.ImageAutoRotate = self.image_auto_rotate
        if self.image_brush is not None:
            s.ImageBrush = self.image_brush
        if self.image_create_on_drag is not None:
            s.ImageCreateOnDrag = self.image_create_on_drag
        if self.image_create_treat_as_char is not None:
            s.ImageCreateTreatAsChar = self.image_create_treat_as_char
        if self.image_insert_file_name_in_caption is not None:
            s.ImageInsertFileNameInCaption = self.image_insert_file_name_in_caption
        if self.image_use_text_in_picture is not None:
            s.ImageUseTextInPicture = self.image_use_text_in_picture
        if self.inside_margin_bottom is not None:
            s.InsideMarginBottom = self.inside_margin_bottom
        if self.inside_margin_left is not None:
            s.InsideMarginLeft = self.inside_margin_left
        if self.inside_margin_right is not None:
            s.InsideMarginRight = self.inside_margin_right
        if self.inside_margin_top is not None:
            s.InsideMarginTop = self.inside_margin_top
        if self.original_size_x is not None:
            s.OriginalSizeX = self.original_size_x
        if self.original_size_y is not None:
            s.OriginalSizeY = self.original_size_y
        if self.pic_effect_to is not None:
            s.PicEffectTo = self.pic_effect_to
        if self.reverse is not None:
            s.Reverse = self.reverse
        if self.skip_bottom is not None:
            s.SkipBottom = self.skip_bottom
        if self.skip_left is not None:
            s.SkipLeft = self.skip_left
        if self.skip_right is not None:
            s.SkipRight = self.skip_right
        if self.skip_top is not None:
            s.SkipTop = self.skip_top
        if self.windows_brush is not None:
            s.WindowsBrush = self.windows_brush
        if self.filename is not None:
            s.filename = self.filename


class HDrawImageScissoringSet(HasHSet, Protocol):
    """HParameterSet.HDrawImageScissoring 의 셋 Protocol."""

    HandleIndex: int
    Xoffset: int
    Yoffset: int


@dataclass
class DrawImageScissoring(ParameterAction):
    """그리기 그림 개체를 자른다."""

    action_id: ClassVar[str] = (
        "DrawImageScissoring"  # TODO: 런타임 검증 (셋명 기반 추정)
    )
    set_name: ClassVar[str] = "HDrawImageScissoring"
    handle_index: int | None = None
    x_offset: int | None = None
    y_offset: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HDrawImageScissoringSet", pset)
        if self.handle_index is not None:
            s.HandleIndex = self.handle_index
        if self.x_offset is not None:
            s.Xoffset = self.x_offset
        if self.y_offset is not None:
            s.Yoffset = self.y_offset


class HDrawLayOutSet(HasHSet, Protocol):
    """HParameterSet.HDrawLayOut 의 셋 Protocol."""

    CreateNumPt: int


@dataclass
class DrawLayOut(ParameterAction):
    """그리기 개체의 배치를 설정한다."""

    action_id: ClassVar[str] = "DrawLayOut"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HDrawLayOut"
    create_num_pt: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HDrawLayOutSet", pset)
        if self.create_num_pt is not None:
            s.CreateNumPt = self.create_num_pt


class HDrawLineAttrSet(HasHSet, Protocol):
    """HParameterSet.HDrawLineAttr 의 셋 Protocol."""

    Alpha: int
    Color: int
    EndCap: int
    HeadFill: int
    HeadSize: int
    HeadStyle: int
    OutLineStyle: int
    TailFill: int
    TailSize: int
    TailStyle: int
    Width: int
    style: int


@dataclass
class DrawLineAttr(ParameterAction):
    """그리기 개체의 선 속성을 설정한다."""

    action_id: ClassVar[str] = "DrawLineAttr"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HDrawLineAttr"
    alpha: int | None = None
    color: int | None = None
    end_cap: int | None = None
    head_fill: int | None = None
    head_size: int | None = None
    head_style: int | None = None
    out_line_style: int | None = None
    tail_fill: int | None = None
    tail_size: int | None = None
    tail_style: int | None = None
    width: int | None = None
    style: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HDrawLineAttrSet", pset)
        if self.alpha is not None:
            s.Alpha = self.alpha
        if self.color is not None:
            s.Color = self.color
        if self.end_cap is not None:
            s.EndCap = self.end_cap
        if self.head_fill is not None:
            s.HeadFill = self.head_fill
        if self.head_size is not None:
            s.HeadSize = self.head_size
        if self.head_style is not None:
            s.HeadStyle = self.head_style
        if self.out_line_style is not None:
            s.OutLineStyle = self.out_line_style
        if self.tail_fill is not None:
            s.TailFill = self.tail_fill
        if self.tail_size is not None:
            s.TailSize = self.tail_size
        if self.tail_style is not None:
            s.TailStyle = self.tail_style
        if self.width is not None:
            s.Width = self.width
        if self.style is not None:
            s.style = self.style


class HDrawObjTemplateSaveSet(HasHSet, Protocol):
    """HParameterSet.HDrawObjTemplateSave 의 셋 Protocol."""

    DrawTemplateCategory: str
    DrawTemplateType: int
    DrawTemplateTypeItem: str


@dataclass
class DrawObjTemplateSave(ParameterAction):
    """그리기 개체를 꾸러미로 저장한다."""

    action_id: ClassVar[str] = (
        "DrawObjTemplateSave"  # TODO: 런타임 검증 (셋명 기반 추정)
    )
    set_name: ClassVar[str] = "HDrawObjTemplateSave"
    draw_template_category: str | None = None
    draw_template_type: int | None = None
    draw_template_type_item: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HDrawObjTemplateSaveSet", pset)
        if self.draw_template_category is not None:
            s.DrawTemplateCategory = self.draw_template_category
        if self.draw_template_type is not None:
            s.DrawTemplateType = self.draw_template_type
        if self.draw_template_type_item is not None:
            s.DrawTemplateTypeItem = self.draw_template_type_item


class HDrawRectTypeSet(HasHSet, Protocol):
    """HParameterSet.HDrawRectType 의 셋 Protocol."""

    type: int


@dataclass
class DrawRectType(ParameterAction):
    """그리기 사각형 종류를 설정한다."""

    action_id: ClassVar[str] = "DrawRectType"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HDrawRectType"
    type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HDrawRectTypeSet", pset)
        if self.type is not None:
            s.type = self.type


class HDrawResizeSet(HasHSet, Protocol):
    """HParameterSet.HDrawResize 의 셋 Protocol."""

    HandleIndex: int
    Mode: int
    Xoffset: int
    Yoffset: int


@dataclass
class DrawResize(ParameterAction):
    """그리기 개체의 크기를 조절한다."""

    action_id: ClassVar[str] = "DrawResize"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HDrawResize"
    handle_index: int | None = None
    mode: int | None = None
    x_offset: int | None = None
    y_offset: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HDrawResizeSet", pset)
        if self.handle_index is not None:
            s.HandleIndex = self.handle_index
        if self.mode is not None:
            s.Mode = self.mode
        if self.x_offset is not None:
            s.Xoffset = self.x_offset
        if self.y_offset is not None:
            s.Yoffset = self.y_offset


class HDrawRotateSet(HasHSet, Protocol):
    """HParameterSet.HDrawRotate 의 셋 Protocol."""

    Angle: int
    CenterX: int
    CenterY: int
    Command: int
    ObjectCenterX: int
    ObjectCenterY: int
    RotateImage: int


@dataclass
class DrawRotate(ParameterAction):
    """그리기 개체를 회전한다."""

    action_id: ClassVar[str] = "DrawRotate"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HDrawRotate"
    angle: int | None = None
    center_x: int | None = None
    center_y: int | None = None
    command: int | None = None
    object_center_x: int | None = None
    object_center_y: int | None = None
    rotate_image: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HDrawRotateSet", pset)
        if self.angle is not None:
            s.Angle = self.angle
        if self.center_x is not None:
            s.CenterX = self.center_x
        if self.center_y is not None:
            s.CenterY = self.center_y
        if self.command is not None:
            s.Command = self.command
        if self.object_center_x is not None:
            s.ObjectCenterX = self.object_center_x
        if self.object_center_y is not None:
            s.ObjectCenterY = self.object_center_y
        if self.rotate_image is not None:
            s.RotateImage = self.rotate_image


class HDrawScActionSet(HasHSet, Protocol):
    """HParameterSet.HDrawScAction 의 셋 Protocol."""

    HorzFlip: int
    RotateAngel: int
    RotateCenterX: int
    RotateCenterY: int
    VertFlip: int


@dataclass
class DrawScAction(ParameterAction):
    """그리기 개체의 회전·뒤집기 동작을 수행한다."""

    action_id: ClassVar[str] = "DrawScAction"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HDrawScAction"
    horz_flip: int | None = None
    rotate_angel: int | None = None
    rotate_center_x: int | None = None
    rotate_center_y: int | None = None
    vert_flip: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HDrawScActionSet", pset)
        if self.horz_flip is not None:
            s.HorzFlip = self.horz_flip
        if self.rotate_angel is not None:
            s.RotateAngel = self.rotate_angel
        if self.rotate_center_x is not None:
            s.RotateCenterX = self.rotate_center_x
        if self.rotate_center_y is not None:
            s.RotateCenterY = self.rotate_center_y
        if self.vert_flip is not None:
            s.VertFlip = self.vert_flip


class HDrawShadowSet(HasHSet, Protocol):
    """HParameterSet.HDrawShadow 의 셋 Protocol."""

    ShadowAlpha: int
    ShadowColor: int
    ShadowOffsetX: int
    ShadowOffsetY: int
    ShadowType: int


@dataclass
class DrawShadow(ParameterAction):
    """그리기 개체의 그림자를 설정한다."""

    action_id: ClassVar[str] = "DrawShadow"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HDrawShadow"
    shadow_alpha: int | None = None
    shadow_color: int | None = None
    shadow_offset_x: int | None = None
    shadow_offset_y: int | None = None
    shadow_type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HDrawShadowSet", pset)
        if self.shadow_alpha is not None:
            s.ShadowAlpha = self.shadow_alpha
        if self.shadow_color is not None:
            s.ShadowColor = self.shadow_color
        if self.shadow_offset_x is not None:
            s.ShadowOffsetX = self.shadow_offset_x
        if self.shadow_offset_y is not None:
            s.ShadowOffsetY = self.shadow_offset_y
        if self.shadow_type is not None:
            s.ShadowType = self.shadow_type


class HDrawShearSet(HasHSet, Protocol):
    """HParameterSet.HDrawShear 의 셋 Protocol."""

    XFactor: int
    YFactor: int


@dataclass
class DrawShear(ParameterAction):
    """그리기 개체를 기울인다."""

    action_id: ClassVar[str] = "DrawShear"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HDrawShear"
    x_factor: int | None = None
    y_factor: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HDrawShearSet", pset)
        if self.x_factor is not None:
            s.XFactor = self.x_factor
        if self.y_factor is not None:
            s.YFactor = self.y_factor


class HDrawSoEquationOptionSet(HasHSet, Protocol):
    """HParameterSet.HDrawSoEquationOption 의 셋 Protocol."""

    AutoConvert: int
    ScriptDefault: int


@dataclass
class DrawSoEquationOption(ParameterAction):
    """그리기 수식 입력 옵션을 설정한다."""

    action_id: ClassVar[str] = (
        "DrawSoEquationOption"  # TODO: 런타임 검증 (셋명 기반 추정)
    )
    set_name: ClassVar[str] = "HDrawSoEquationOption"
    auto_convert: int | None = None
    script_default: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HDrawSoEquationOptionSet", pset)
        if self.auto_convert is not None:
            s.AutoConvert = self.auto_convert
        if self.script_default is not None:
            s.ScriptDefault = self.script_default


class HDrawSoMouseOptionSet(HasHSet, Protocol):
    """HParameterSet.HDrawSoMouseOption 의 셋 Protocol."""

    CreateOnDrag: int
    CreateOnDragShowTooltip: int
    EasySelect: int


@dataclass
class DrawSoMouseOption(ParameterAction):
    """그리기 개체 마우스 동작 옵션을 설정한다."""

    action_id: ClassVar[str] = "DrawSoMouseOption"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HDrawSoMouseOption"
    create_on_drag: int | None = None
    create_on_drag_show_tooltip: int | None = None
    easy_select: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HDrawSoMouseOptionSet", pset)
        if self.create_on_drag is not None:
            s.CreateOnDrag = self.create_on_drag
        if self.create_on_drag_show_tooltip is not None:
            s.CreateOnDragShowTooltip = self.create_on_drag_show_tooltip
        if self.easy_select is not None:
            s.EasySelect = self.easy_select


class HDrawTextBoxSet(HasHSet, Protocol):
    """HParameterSet.HDrawTextBox 의 셋 Protocol."""

    Dirty: int
    Editable: int
    LineWrap: int
    MarginBottom: int
    MarginLeft: int
    MarginRight: int
    MarginTop: int
    TextDirection: int
    VertAlign: int


@dataclass
class DrawTextBox(ParameterAction):
    """그리기 글상자의 속성을 설정한다."""

    action_id: ClassVar[str] = "DrawTextBox"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HDrawTextBox"
    dirty: int | None = None
    editable: int | None = None
    line_wrap: int | None = None
    margin_bottom: int | None = None
    margin_left: int | None = None
    margin_right: int | None = None
    margin_top: int | None = None
    text_direction: int | None = None
    vert_align: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HDrawTextBoxSet", pset)
        if self.dirty is not None:
            s.Dirty = self.dirty
        if self.editable is not None:
            s.Editable = self.editable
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
        if self.text_direction is not None:
            s.TextDirection = self.text_direction
        if self.vert_align is not None:
            s.VertAlign = self.vert_align


class HDrawTextartSet(HasHSet, Protocol):
    """HParameterSet.HDrawTextart 의 셋 Protocol."""

    AlignType: int
    Apply: int
    CharSpacing: int
    FontName: str
    FontStyle: str
    FontType: int
    LineSpacing: int
    NumberOfLines: int
    ShadowColor: int
    ShadowOffsetX: int
    ShadowOffsetY: int
    ShadowType: int
    Shape: int
    string: str


@dataclass
class DrawTextart(ParameterAction):
    """그리기 글맵시의 속성을 설정한다."""

    action_id: ClassVar[str] = "DrawTextart"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HDrawTextart"
    align_type: int | None = None
    apply: int | None = None
    char_spacing: int | None = None
    font_name: str | None = None
    font_style: str | None = None
    font_type: int | None = None
    line_spacing: int | None = None
    number_of_lines: int | None = None
    shadow_color: int | None = None
    shadow_offset_x: int | None = None
    shadow_offset_y: int | None = None
    shadow_type: int | None = None
    shape: int | None = None
    string: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HDrawTextartSet", pset)
        if self.align_type is not None:
            s.AlignType = self.align_type
        if self.apply is not None:
            s.Apply = self.apply
        if self.char_spacing is not None:
            s.CharSpacing = self.char_spacing
        if self.font_name is not None:
            s.FontName = self.font_name
        if self.font_style is not None:
            s.FontStyle = self.font_style
        if self.font_type is not None:
            s.FontType = self.font_type
        if self.line_spacing is not None:
            s.LineSpacing = self.line_spacing
        if self.number_of_lines is not None:
            s.NumberOfLines = self.number_of_lines
        if self.shadow_color is not None:
            s.ShadowColor = self.shadow_color
        if self.shadow_offset_x is not None:
            s.ShadowOffsetX = self.shadow_offset_x
        if self.shadow_offset_y is not None:
            s.ShadowOffsetY = self.shadow_offset_y
        if self.shadow_type is not None:
            s.ShadowType = self.shadow_type
        if self.shape is not None:
            s.Shape = self.shape
        if self.string is not None:
            s.string = self.string


class HDrawVideoAttrSet(HasHSet, Protocol):
    """HParameterSet.HDrawVideoAttr 의 셋 Protocol."""

    VideoEmbedded: int
    VideoFrameImage: str
    VideoPath: str
    VideoTag: str
    VideoType: int


@dataclass
class DrawVideoAttr(ParameterAction):
    """그리기 동영상 개체의 속성을 설정한다."""

    action_id: ClassVar[str] = "DrawVideoAttr"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HDrawVideoAttr"
    video_embedded: int | None = None
    video_frame_image: str | None = None
    video_path: str | None = None
    video_tag: str | None = None
    video_type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HDrawVideoAttrSet", pset)
        if self.video_embedded is not None:
            s.VideoEmbedded = self.video_embedded
        if self.video_frame_image is not None:
            s.VideoFrameImage = self.video_frame_image
        if self.video_path is not None:
            s.VideoPath = self.video_path
        if self.video_tag is not None:
            s.VideoTag = self.video_tag
        if self.video_type is not None:
            s.VideoType = self.video_type
