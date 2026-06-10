"""기타 액션 입력 빌더 (컨트롤 데이터, 글머리 장식, 덧말, 엔진 속성, 수식 등)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar, Protocol, cast

from .._com import HasHSet
from .base import ParameterAction


class HCtrlDataSet(HasHSet, Protocol):
    """HParameterSet.HCtrlData 의 셋 Protocol."""

    name: str


@dataclass
class CtrlData(ParameterAction):
    """컨트롤의 사용자 데이터(이름)를 설정한다."""

    action_id: ClassVar[str] = "CtrlData"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HCtrlData"
    name: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HCtrlDataSet", pset)
        if self.name is not None:
            s.name = self.name


class HDropCapSet(HasHSet, Protocol):
    """HParameterSet.HDropCap 의 셋 Protocol."""

    FaceColor: int
    FaceName: str
    LineColor: int
    LineStyle: int
    LineWeight: int
    Spacing: int
    style: int


@dataclass
class DropCap(ParameterAction):
    """문단의 첫 글자를 큰 글자(글머리 장식)로 만든다."""

    action_id: ClassVar[str] = "DropCap"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HDropCap"
    face_color: int | None = None
    face_name: str | None = None
    line_color: int | None = None
    line_style: int | None = None
    line_weight: int | None = None
    spacing: int | None = None
    style: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HDropCapSet", pset)
        if self.face_color is not None:
            s.FaceColor = self.face_color
        if self.face_name is not None:
            s.FaceName = self.face_name
        if self.line_color is not None:
            s.LineColor = self.line_color
        if self.line_style is not None:
            s.LineStyle = self.line_style
        if self.line_weight is not None:
            s.LineWeight = self.line_weight
        if self.spacing is not None:
            s.Spacing = self.spacing
        if self.style is not None:
            s.style = self.style


class HDutmalSet(HasHSet, Protocol):
    """HParameterSet.HDutmal 의 셋 Protocol."""

    Align: int
    CtrlID: int
    CurrentAID: int
    Delete: int
    FsizeRatio: int
    InsertAID: int
    Modify: int
    PosType: int
    ResultText: str
    StyleNo: int
    SubText: str
    option: int


@dataclass
class Dutmal(ParameterAction):
    """덧말(본문 위/아래 보조 글자)을 삽입·편집한다."""

    action_id: ClassVar[str] = "Dutmal"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HDutmal"
    align: int | None = None
    ctrl_id: int | None = None
    current_aid: int | None = None
    delete: int | None = None
    fsize_ratio: int | None = None
    insert_aid: int | None = None
    modify: int | None = None
    pos_type: int | None = None
    result_text: str | None = None
    style_no: int | None = None
    sub_text: str | None = None
    option: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HDutmalSet", pset)
        if self.align is not None:
            s.Align = self.align
        if self.ctrl_id is not None:
            s.CtrlID = self.ctrl_id
        if self.current_aid is not None:
            s.CurrentAID = self.current_aid
        if self.delete is not None:
            s.Delete = self.delete
        if self.fsize_ratio is not None:
            s.FsizeRatio = self.fsize_ratio
        if self.insert_aid is not None:
            s.InsertAID = self.insert_aid
        if self.modify is not None:
            s.Modify = self.modify
        if self.pos_type is not None:
            s.PosType = self.pos_type
        if self.result_text is not None:
            s.ResultText = self.result_text
        if self.style_no is not None:
            s.StyleNo = self.style_no
        if self.sub_text is not None:
            s.SubText = self.sub_text
        if self.option is not None:
            s.option = self.option


class HEnginePropertiesSet(HasHSet, Protocol):
    """HParameterSet.HEngineProperties 의 셋 Protocol."""

    CtrlMaskAs2002: int
    DoAnyCursorEdit: int
    DoOutlineStyle: int
    EnableAutoSpell: int
    FaxDriver: str
    ImageAutoCheck: int
    InsertLock: int
    OpenNewWindow: int
    OptimizeWebHwpCopy: int
    PDFDriver: str
    ShowGuildLines: int
    TabMoveCell: int


@dataclass
class EngineProperties(ParameterAction):
    """엔진 동작 옵션(편집·맞춤법·드라이버 등)을 설정한다."""

    action_id: ClassVar[str] = "EngineProperties"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HEngineProperties"
    ctrl_mask_as2002: int | None = None
    do_any_cursor_edit: int | None = None
    do_outline_style: int | None = None
    enable_auto_spell: int | None = None
    fax_driver: str | None = None
    image_auto_check: int | None = None
    insert_lock: int | None = None
    open_new_window: int | None = None
    optimize_web_hwp_copy: int | None = None
    pdf_driver: str | None = None
    show_guild_lines: int | None = None
    tab_move_cell: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HEnginePropertiesSet", pset)
        if self.ctrl_mask_as2002 is not None:
            s.CtrlMaskAs2002 = self.ctrl_mask_as2002
        if self.do_any_cursor_edit is not None:
            s.DoAnyCursorEdit = self.do_any_cursor_edit
        if self.do_outline_style is not None:
            s.DoOutlineStyle = self.do_outline_style
        if self.enable_auto_spell is not None:
            s.EnableAutoSpell = self.enable_auto_spell
        if self.fax_driver is not None:
            s.FaxDriver = self.fax_driver
        if self.image_auto_check is not None:
            s.ImageAutoCheck = self.image_auto_check
        if self.insert_lock is not None:
            s.InsertLock = self.insert_lock
        if self.open_new_window is not None:
            s.OpenNewWindow = self.open_new_window
        if self.optimize_web_hwp_copy is not None:
            s.OptimizeWebHwpCopy = self.optimize_web_hwp_copy
        if self.pdf_driver is not None:
            s.PDFDriver = self.pdf_driver
        if self.show_guild_lines is not None:
            s.ShowGuildLines = self.show_guild_lines
        if self.tab_move_cell is not None:
            s.TabMoveCell = self.tab_move_cell


class HEqEditSet(HasHSet, Protocol):
    """HParameterSet.HEqEdit 의 셋 Protocol."""

    AdjustPrevObjAttr: int
    AdjustSelection: int
    AdjustTextbox: int
    AffectsLine: int
    AllowOverlap: int
    ApplyTo: int
    BaseUnit: int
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
    PageNumber: int
    ProtectSize: int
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
class EqEdit(ParameterAction):
    """수식을 삽입하거나 수식 개체의 속성을 설정한다."""

    action_id: ClassVar[str] = "EqEdit"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HEqEdit"
    adjust_prev_obj_attr: int | None = None
    adjust_selection: int | None = None
    adjust_textbox: int | None = None
    affects_line: int | None = None
    allow_overlap: int | None = None
    apply_to: int | None = None
    base_unit: int | None = None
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
    page_number: int | None = None
    protect_size: int | None = None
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
        s = cast("HEqEditSet", pset)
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
        if self.page_number is not None:
            s.PageNumber = self.page_number
        if self.protect_size is not None:
            s.ProtectSize = self.protect_size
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


class HExchangeFootnoteEndNoteSet(HasHSet, Protocol):
    """HParameterSet.HExchangeFootnoteEndNote 의 셋 Protocol."""

    Flag: int


@dataclass
class ExchangeFootnoteEndNote(ParameterAction):
    """각주와 미주를 서로 교체한다."""

    action_id: ClassVar[str] = (
        "ExchangeFootnoteEndNote"  # TODO: 런타임 검증 (셋명 기반 추정)
    )
    set_name: ClassVar[str] = "HExchangeFootnoteEndNote"
    flag: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HExchangeFootnoteEndNoteSet", pset)
        if self.flag is not None:
            s.Flag = self.flag


class HFieldCtrlSet(HasHSet, Protocol):
    """HParameterSet.HFieldCtrl 의 셋 Protocol."""

    Command: str
    Editable: int
    FieldDirty: int
    MemoType: int
    User: str


@dataclass
class FieldCtrl(ParameterAction):
    """필드(누름틀 등) 컨트롤의 속성을 설정한다."""

    action_id: ClassVar[str] = "FieldCtrl"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HFieldCtrl"
    command: str | None = None
    editable: int | None = None
    field_dirty: int | None = None
    memo_type: int | None = None
    user: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFieldCtrlSet", pset)
        if self.command is not None:
            s.Command = self.command
        if self.editable is not None:
            s.Editable = self.editable
        if self.field_dirty is not None:
            s.FieldDirty = self.field_dirty
        if self.memo_type is not None:
            s.MemoType = self.memo_type
        if self.user is not None:
            s.User = self.user


class HFlashPropertiesSet(HasHSet, Protocol):
    """HParameterSet.HFlashProperties 의 셋 Protocol."""

    AutoPlay: int
    Base: str
    BgColor: int
    LoopPlay: int
    Qulaity: str
    Scale: str
    ShowMenu: int
    WMode: str


@dataclass
class FlashProperties(ParameterAction):
    """삽입된 플래시(SWF) 개체의 재생 속성을 설정한다."""

    action_id: ClassVar[str] = "FlashProperties"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HFlashProperties"
    auto_play: int | None = None
    base: str | None = None
    bg_color: int | None = None
    loop_play: int | None = None
    qulaity: str | None = None
    scale: str | None = None
    show_menu: int | None = None
    w_mode: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFlashPropertiesSet", pset)
        if self.auto_play is not None:
            s.AutoPlay = self.auto_play
        if self.base is not None:
            s.Base = self.base
        if self.bg_color is not None:
            s.BgColor = self.bg_color
        if self.loop_play is not None:
            s.LoopPlay = self.loop_play
        if self.qulaity is not None:
            s.Qulaity = self.qulaity
        if self.scale is not None:
            s.Scale = self.scale
        if self.show_menu is not None:
            s.ShowMenu = self.show_menu
        if self.w_mode is not None:
            s.WMode = self.w_mode


class HFootnoteShapeSet(HasHSet, Protocol):
    """HParameterSet.HFootnoteShape 의 셋 Protocol."""

    BeneathText: int
    LineColor: int
    LineLength: int
    LineType: int
    LineWidth: int
    NewNumber: int
    NumberFormat: int
    PlaceAt: int
    PrefixChar: int
    Restart: int
    SpaceAboveLine: int
    SpaceBelowLine: int
    SpaceBetweenNotes: int
    Suffix: int
    SuperScript: int
    UserChar: int


@dataclass
class FootnoteShape(ParameterAction):
    """각주/미주의 번호 모양과 구분선 등 모양을 설정한다."""

    action_id: ClassVar[str] = "FootnoteShape"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HFootnoteShape"
    beneath_text: int | None = None
    line_color: int | None = None
    line_length: int | None = None
    line_type: int | None = None
    line_width: int | None = None
    new_number: int | None = None
    number_format: int | None = None
    place_at: int | None = None
    prefix_char: int | None = None
    restart: int | None = None
    space_above_line: int | None = None
    space_below_line: int | None = None
    space_between_notes: int | None = None
    suffix: int | None = None
    super_script: int | None = None
    user_char: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFootnoteShapeSet", pset)
        if self.beneath_text is not None:
            s.BeneathText = self.beneath_text
        if self.line_color is not None:
            s.LineColor = self.line_color
        if self.line_length is not None:
            s.LineLength = self.line_length
        if self.line_type is not None:
            s.LineType = self.line_type
        if self.line_width is not None:
            s.LineWidth = self.line_width
        if self.new_number is not None:
            s.NewNumber = self.new_number
        if self.number_format is not None:
            s.NumberFormat = self.number_format
        if self.place_at is not None:
            s.PlaceAt = self.place_at
        if self.prefix_char is not None:
            s.PrefixChar = self.prefix_char
        if self.restart is not None:
            s.Restart = self.restart
        if self.space_above_line is not None:
            s.SpaceAboveLine = self.space_above_line
        if self.space_below_line is not None:
            s.SpaceBelowLine = self.space_below_line
        if self.space_between_notes is not None:
            s.SpaceBetweenNotes = self.space_between_notes
        if self.suffix is not None:
            s.Suffix = self.suffix
        if self.super_script is not None:
            s.SuperScript = self.super_script
        if self.user_char is not None:
            s.UserChar = self.user_char


class HFtpUploadSet(HasHSet, Protocol):
    """HParameterSet.HFtpUpload 의 셋 Protocol."""

    Directory: str
    Password: str
    Port: int
    SaveType: int
    Server: str
    UserName: str
    filename: str


@dataclass
class FtpUpload(ParameterAction):
    """현재 문서를 FTP 서버로 업로드한다."""

    action_id: ClassVar[str] = "FtpUpload"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HFtpUpload"
    directory: str | None = None
    password: str | None = None
    port: int | None = None
    save_type: int | None = None
    server: str | None = None
    user_name: str | None = None
    filename: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFtpUploadSet", pset)
        if self.directory is not None:
            s.Directory = self.directory
        if self.password is not None:
            s.Password = self.password
        if self.port is not None:
            s.Port = self.port
        if self.save_type is not None:
            s.SaveType = self.save_type
        if self.server is not None:
            s.Server = self.server
        if self.user_name is not None:
            s.UserName = self.user_name
        if self.filename is not None:
            s.filename = self.filename


class HGetTextSet(HasHSet, Protocol):
    """HParameterSet.HGetText 의 셋 Protocol."""

    Text: str


@dataclass
class GetText(ParameterAction):
    """본문 텍스트 추출용 파라미터를 설정한다."""

    action_id: ClassVar[str] = "GetText"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HGetText"
    text: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HGetTextSet", pset)
        if self.text is not None:
            s.Text = self.text


class HGotoESet(HasHSet, Protocol):
    """HParameterSet.HGotoE 의 셋 Protocol."""

    SetSelectionIndex: int


@dataclass
class GotoE(ParameterAction):
    """지정한 위치(선택 인덱스)로 캐럿을 이동한다."""

    action_id: ClassVar[str] = "GotoE"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HGotoE"
    set_selection_index: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HGotoESet", pset)
        if self.set_selection_index is not None:
            s.SetSelectionIndex = self.set_selection_index
