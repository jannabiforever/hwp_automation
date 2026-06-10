"""인쇄 관련 액션."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar, Protocol, cast

from .._com import HasHSet
from .base import ParameterAction


class HPrintSet(HasHSet, Protocol):
    """HParameterSet.HPrint 의 셋 Protocol."""

    BinderHole: int
    BinderHoleType: int
    Collate: int
    Device: int
    DocAuthor: str
    DocTitle: str
    DontCallEndPage: int
    EvenOddPageType: int
    Flags: int
    FromPreView: int
    GraphicEffect: int
    GraphicQuality: int
    IdcPrintWallPaper: int
    ImageResampling: int
    InitialView: int
    LastBlankPage: int
    NumCopy: int
    OverlapSize: int
    PageLayout: int
    PanelView: int
    Pause: int
    PrintAutoFootNote: int
    PrintAutoFootnoteCtext: str
    PrintAutoFootnoteLtext: str
    PrintAutoFootnoteRtext: str
    PrintAutoHeadNote: int
    PrintAutoHeadnoteCtext: str
    PrintAutoHeadnoteLtext: str
    PrintAutoHeadnoteRtext: str
    PrintBarcode: int
    PrintClickHere: int
    PrintColorSet: int
    PrintCropMark: int
    PrintDrawObj: int
    PrintFormObj: int
    PrintImage: int
    PrintMarkPen: int
    PrintMemo: int
    PrintMemoContents: int
    PrintMethod: int
    PrintMultiFile: int
    PrintPronounce: int
    PrintRevision: int
    PrintToFile: int
    PrintWithoutBlank: int
    PrinterName: str
    PrinterPaperLength: int
    PrinterPaperSize: int
    PrinterPaperWidth: int
    PromptOnly: int
    Range: int
    RangeCustom: str
    RangeIncludeLinkedDoc: int
    ReverseOrder: int
    SaveFormat: int
    ShapeObjRotateAngle: int
    ShapeObjShear: int
    UseHft2Ttf: int
    UseThread: int
    UserOrder: int
    UsingPagenum: int
    ZoomX: int
    ZoomY: int
    filename: str
    resolution: int


@dataclass
class Print(ParameterAction):
    """문서를 인쇄한다."""

    action_id: ClassVar[str] = "Print"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HPrint"
    binder_hole: int | None = None
    binder_hole_type: int | None = None
    collate: int | None = None
    device: int | None = None
    doc_author: str | None = None
    doc_title: str | None = None
    dont_call_end_page: int | None = None
    even_odd_page_type: int | None = None
    flags: int | None = None
    from_pre_view: int | None = None
    graphic_effect: int | None = None
    graphic_quality: int | None = None
    idc_print_wall_paper: int | None = None
    image_resampling: int | None = None
    initial_view: int | None = None
    last_blank_page: int | None = None
    num_copy: int | None = None
    overlap_size: int | None = None
    page_layout: int | None = None
    panel_view: int | None = None
    pause: int | None = None
    print_auto_foot_note: int | None = None
    print_auto_footnote_ctext: str | None = None
    print_auto_footnote_ltext: str | None = None
    print_auto_footnote_rtext: str | None = None
    print_auto_head_note: int | None = None
    print_auto_headnote_ctext: str | None = None
    print_auto_headnote_ltext: str | None = None
    print_auto_headnote_rtext: str | None = None
    print_barcode: int | None = None
    print_click_here: int | None = None
    print_color_set: int | None = None
    print_crop_mark: int | None = None
    print_draw_obj: int | None = None
    print_form_obj: int | None = None
    print_image: int | None = None
    print_mark_pen: int | None = None
    print_memo: int | None = None
    print_memo_contents: int | None = None
    print_method: int | None = None
    print_multi_file: int | None = None
    print_pronounce: int | None = None
    print_revision: int | None = None
    print_to_file: int | None = None
    print_without_blank: int | None = None
    printer_name: str | None = None
    printer_paper_length: int | None = None
    printer_paper_size: int | None = None
    printer_paper_width: int | None = None
    prompt_only: int | None = None
    range: int | None = None
    range_custom: str | None = None
    range_include_linked_doc: int | None = None
    reverse_order: int | None = None
    save_format: int | None = None
    shape_obj_rotate_angle: int | None = None
    shape_obj_shear: int | None = None
    use_hft2_ttf: int | None = None
    use_thread: int | None = None
    user_order: int | None = None
    using_pagenum: int | None = None
    zoom_x: int | None = None
    zoom_y: int | None = None
    filename: str | None = None
    resolution: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HPrintSet", pset)
        if self.binder_hole is not None:
            s.BinderHole = self.binder_hole
        if self.binder_hole_type is not None:
            s.BinderHoleType = self.binder_hole_type
        if self.collate is not None:
            s.Collate = self.collate
        if self.device is not None:
            s.Device = self.device
        if self.doc_author is not None:
            s.DocAuthor = self.doc_author
        if self.doc_title is not None:
            s.DocTitle = self.doc_title
        if self.dont_call_end_page is not None:
            s.DontCallEndPage = self.dont_call_end_page
        if self.even_odd_page_type is not None:
            s.EvenOddPageType = self.even_odd_page_type
        if self.flags is not None:
            s.Flags = self.flags
        if self.from_pre_view is not None:
            s.FromPreView = self.from_pre_view
        if self.graphic_effect is not None:
            s.GraphicEffect = self.graphic_effect
        if self.graphic_quality is not None:
            s.GraphicQuality = self.graphic_quality
        if self.idc_print_wall_paper is not None:
            s.IdcPrintWallPaper = self.idc_print_wall_paper
        if self.image_resampling is not None:
            s.ImageResampling = self.image_resampling
        if self.initial_view is not None:
            s.InitialView = self.initial_view
        if self.last_blank_page is not None:
            s.LastBlankPage = self.last_blank_page
        if self.num_copy is not None:
            s.NumCopy = self.num_copy
        if self.overlap_size is not None:
            s.OverlapSize = self.overlap_size
        if self.page_layout is not None:
            s.PageLayout = self.page_layout
        if self.panel_view is not None:
            s.PanelView = self.panel_view
        if self.pause is not None:
            s.Pause = self.pause
        if self.print_auto_foot_note is not None:
            s.PrintAutoFootNote = self.print_auto_foot_note
        if self.print_auto_footnote_ctext is not None:
            s.PrintAutoFootnoteCtext = self.print_auto_footnote_ctext
        if self.print_auto_footnote_ltext is not None:
            s.PrintAutoFootnoteLtext = self.print_auto_footnote_ltext
        if self.print_auto_footnote_rtext is not None:
            s.PrintAutoFootnoteRtext = self.print_auto_footnote_rtext
        if self.print_auto_head_note is not None:
            s.PrintAutoHeadNote = self.print_auto_head_note
        if self.print_auto_headnote_ctext is not None:
            s.PrintAutoHeadnoteCtext = self.print_auto_headnote_ctext
        if self.print_auto_headnote_ltext is not None:
            s.PrintAutoHeadnoteLtext = self.print_auto_headnote_ltext
        if self.print_auto_headnote_rtext is not None:
            s.PrintAutoHeadnoteRtext = self.print_auto_headnote_rtext
        if self.print_barcode is not None:
            s.PrintBarcode = self.print_barcode
        if self.print_click_here is not None:
            s.PrintClickHere = self.print_click_here
        if self.print_color_set is not None:
            s.PrintColorSet = self.print_color_set
        if self.print_crop_mark is not None:
            s.PrintCropMark = self.print_crop_mark
        if self.print_draw_obj is not None:
            s.PrintDrawObj = self.print_draw_obj
        if self.print_form_obj is not None:
            s.PrintFormObj = self.print_form_obj
        if self.print_image is not None:
            s.PrintImage = self.print_image
        if self.print_mark_pen is not None:
            s.PrintMarkPen = self.print_mark_pen
        if self.print_memo is not None:
            s.PrintMemo = self.print_memo
        if self.print_memo_contents is not None:
            s.PrintMemoContents = self.print_memo_contents
        if self.print_method is not None:
            s.PrintMethod = self.print_method
        if self.print_multi_file is not None:
            s.PrintMultiFile = self.print_multi_file
        if self.print_pronounce is not None:
            s.PrintPronounce = self.print_pronounce
        if self.print_revision is not None:
            s.PrintRevision = self.print_revision
        if self.print_to_file is not None:
            s.PrintToFile = self.print_to_file
        if self.print_without_blank is not None:
            s.PrintWithoutBlank = self.print_without_blank
        if self.printer_name is not None:
            s.PrinterName = self.printer_name
        if self.printer_paper_length is not None:
            s.PrinterPaperLength = self.printer_paper_length
        if self.printer_paper_size is not None:
            s.PrinterPaperSize = self.printer_paper_size
        if self.printer_paper_width is not None:
            s.PrinterPaperWidth = self.printer_paper_width
        if self.prompt_only is not None:
            s.PromptOnly = self.prompt_only
        if self.range is not None:
            s.Range = self.range
        if self.range_custom is not None:
            s.RangeCustom = self.range_custom
        if self.range_include_linked_doc is not None:
            s.RangeIncludeLinkedDoc = self.range_include_linked_doc
        if self.reverse_order is not None:
            s.ReverseOrder = self.reverse_order
        if self.save_format is not None:
            s.SaveFormat = self.save_format
        if self.shape_obj_rotate_angle is not None:
            s.ShapeObjRotateAngle = self.shape_obj_rotate_angle
        if self.shape_obj_shear is not None:
            s.ShapeObjShear = self.shape_obj_shear
        if self.use_hft2_ttf is not None:
            s.UseHft2Ttf = self.use_hft2_ttf
        if self.use_thread is not None:
            s.UseThread = self.use_thread
        if self.user_order is not None:
            s.UserOrder = self.user_order
        if self.using_pagenum is not None:
            s.UsingPagenum = self.using_pagenum
        if self.zoom_x is not None:
            s.ZoomX = self.zoom_x
        if self.zoom_y is not None:
            s.ZoomY = self.zoom_y
        if self.filename is not None:
            s.filename = self.filename
        if self.resolution is not None:
            s.resolution = self.resolution


class HPrintToImageSet(HasHSet, Protocol):
    """HParameterSet.HPrintToImage 의 셋 Protocol."""

    Format: int
    Height: int
    Range: int
    RangeCustom: str
    Width: int
    colordepth: int
    filename: str
    resolution: int


@dataclass
class PrintToImage(ParameterAction):
    """문서를 이미지 파일로 인쇄한다."""

    action_id: ClassVar[str] = "PrintToImage"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HPrintToImage"
    format: int | None = None
    height: int | None = None
    range: int | None = None
    range_custom: str | None = None
    width: int | None = None
    colordepth: int | None = None
    filename: str | None = None
    resolution: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HPrintToImageSet", pset)
        if self.format is not None:
            s.Format = self.format
        if self.height is not None:
            s.Height = self.height
        if self.range is not None:
            s.Range = self.range
        if self.range_custom is not None:
            s.RangeCustom = self.range_custom
        if self.width is not None:
            s.Width = self.width
        if self.colordepth is not None:
            s.colordepth = self.colordepth
        if self.filename is not None:
            s.filename = self.filename
        if self.resolution is not None:
            s.resolution = self.resolution


class HPrintWatermarkSet(HasHSet, Protocol):
    """HParameterSet.HPrintWatermark 의 셋 Protocol."""

    AlphaImage: int
    AlphaText: int
    Brightness: int
    Contrast: int
    DrawFillImageType: int
    FontColor: int
    FontName: str
    FontSize: int
    FontType: int
    PicEffect: int
    PosPage: int
    RotateAngle: int
    ShadowColor: int
    ShadowOffsetX: int
    ShadowOffsetY: int
    ShadowType: int
    TextWrap: int
    WaterMarkEff: int
    WatermarkType: int
    filename: str
    string: str


@dataclass
class PrintWatermark(ParameterAction):
    """인쇄 시 워터마크를 설정한다."""

    action_id: ClassVar[str] = "PrintWatermark"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HPrintWatermark"
    alpha_image: int | None = None
    alpha_text: int | None = None
    brightness: int | None = None
    contrast: int | None = None
    draw_fill_image_type: int | None = None
    font_color: int | None = None
    font_name: str | None = None
    font_size: int | None = None
    font_type: int | None = None
    pic_effect: int | None = None
    pos_page: int | None = None
    rotate_angle: int | None = None
    shadow_color: int | None = None
    shadow_offset_x: int | None = None
    shadow_offset_y: int | None = None
    shadow_type: int | None = None
    text_wrap: int | None = None
    water_mark_eff: int | None = None
    watermark_type: int | None = None
    filename: str | None = None
    string: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HPrintWatermarkSet", pset)
        if self.alpha_image is not None:
            s.AlphaImage = self.alpha_image
        if self.alpha_text is not None:
            s.AlphaText = self.alpha_text
        if self.brightness is not None:
            s.Brightness = self.brightness
        if self.contrast is not None:
            s.Contrast = self.contrast
        if self.draw_fill_image_type is not None:
            s.DrawFillImageType = self.draw_fill_image_type
        if self.font_color is not None:
            s.FontColor = self.font_color
        if self.font_name is not None:
            s.FontName = self.font_name
        if self.font_size is not None:
            s.FontSize = self.font_size
        if self.font_type is not None:
            s.FontType = self.font_type
        if self.pic_effect is not None:
            s.PicEffect = self.pic_effect
        if self.pos_page is not None:
            s.PosPage = self.pos_page
        if self.rotate_angle is not None:
            s.RotateAngle = self.rotate_angle
        if self.shadow_color is not None:
            s.ShadowColor = self.shadow_color
        if self.shadow_offset_x is not None:
            s.ShadowOffsetX = self.shadow_offset_x
        if self.shadow_offset_y is not None:
            s.ShadowOffsetY = self.shadow_offset_y
        if self.shadow_type is not None:
            s.ShadowType = self.shadow_type
        if self.text_wrap is not None:
            s.TextWrap = self.text_wrap
        if self.water_mark_eff is not None:
            s.WaterMarkEff = self.water_mark_eff
        if self.watermark_type is not None:
            s.WatermarkType = self.watermark_type
        if self.filename is not None:
            s.filename = self.filename
        if self.string is not None:
            s.string = self.string
