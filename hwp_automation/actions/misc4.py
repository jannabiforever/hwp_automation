"""기타 액션 입력 빌더 (책갈피, 점자 변환, 글머리표, 캡션, 글자 모양 등)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar, Protocol, cast

from .._com import HasHSet
from .base import ParameterAction


class HBookMarkSet(HasHSet, Protocol):
    """HParameterSet.HBookMark 의 셋 Protocol."""

    Command: int
    name: str
    type: int


@dataclass
class BookMark(ParameterAction):
    """책갈피를 설정한다."""

    action_id: ClassVar[str] = "BookMark"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HBookMark"
    command: int | None = None
    name: str | None = None
    type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HBookMarkSet", pset)
        if self.command is not None:
            s.Command = self.command
        if self.name is not None:
            s.name = self.name
        if self.type is not None:
            s.type = self.type


class HBrailleConvertSet(HasHSet, Protocol):
    """HParameterSet.HBrailleConvert 의 셋 Protocol."""

    CharHeight: int
    CharSpacing: int
    FontName: str
    FontType: int
    LineCharApply: int
    LineCharType: int
    LineSpacing: int
    PaperApply: int
    PaperType: int
    ResultType: int
    TargetView: int


@dataclass
class BrailleConvert(ParameterAction):
    """점자 변환 옵션을 설정한다."""

    action_id: ClassVar[str] = "BrailleConvert"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HBrailleConvert"
    char_height: int | None = None
    char_spacing: int | None = None
    font_name: str | None = None
    font_type: int | None = None
    line_char_apply: int | None = None
    line_char_type: int | None = None
    line_spacing: int | None = None
    paper_apply: int | None = None
    paper_type: int | None = None
    result_type: int | None = None
    target_view: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HBrailleConvertSet", pset)
        if self.char_height is not None:
            s.CharHeight = self.char_height
        if self.char_spacing is not None:
            s.CharSpacing = self.char_spacing
        if self.font_name is not None:
            s.FontName = self.font_name
        if self.font_type is not None:
            s.FontType = self.font_type
        if self.line_char_apply is not None:
            s.LineCharApply = self.line_char_apply
        if self.line_char_type is not None:
            s.LineCharType = self.line_char_type
        if self.line_spacing is not None:
            s.LineSpacing = self.line_spacing
        if self.paper_apply is not None:
            s.PaperApply = self.paper_apply
        if self.paper_type is not None:
            s.PaperType = self.paper_type
        if self.result_type is not None:
            s.ResultType = self.result_type
        if self.target_view is not None:
            s.TargetView = self.target_view


class HBulletShapeSet(HasHSet, Protocol):
    """HParameterSet.HBulletShape 의 셋 Protocol."""

    Alignment: int
    AutoIndent: int
    BulletChar: int
    Checkable: int
    CheckedBulletChar: int
    HasCharShape: int
    HasImage: int
    TextOffset: int
    TextOffsetType: int
    UseInstWidth: int
    WidthAdjust: int


@dataclass
class BulletShape(ParameterAction):
    """글머리표 모양을 설정한다."""

    action_id: ClassVar[str] = "BulletShape"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HBulletShape"
    alignment: int | None = None
    auto_indent: int | None = None
    bullet_char: int | None = None
    checkable: int | None = None
    checked_bullet_char: int | None = None
    has_char_shape: int | None = None
    has_image: int | None = None
    text_offset: int | None = None
    text_offset_type: int | None = None
    use_inst_width: int | None = None
    width_adjust: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HBulletShapeSet", pset)
        if self.alignment is not None:
            s.Alignment = self.alignment
        if self.auto_indent is not None:
            s.AutoIndent = self.auto_indent
        if self.bullet_char is not None:
            s.BulletChar = self.bullet_char
        if self.checkable is not None:
            s.Checkable = self.checkable
        if self.checked_bullet_char is not None:
            s.CheckedBulletChar = self.checked_bullet_char
        if self.has_char_shape is not None:
            s.HasCharShape = self.has_char_shape
        if self.has_image is not None:
            s.HasImage = self.has_image
        if self.text_offset is not None:
            s.TextOffset = self.text_offset
        if self.text_offset_type is not None:
            s.TextOffsetType = self.text_offset_type
        if self.use_inst_width is not None:
            s.UseInstWidth = self.use_inst_width
        if self.width_adjust is not None:
            s.WidthAdjust = self.width_adjust


class HCaptionSet(HasHSet, Protocol):
    """HParameterSet.HCaption 의 셋 Protocol."""

    CapFullSize: int
    Gap: int
    Side: int
    Width: int


@dataclass
class Caption(ParameterAction):
    """캡션(번호 매기기 대상의 설명문) 위치/크기를 설정한다."""

    action_id: ClassVar[str] = "Caption"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HCaption"
    cap_full_size: int | None = None
    gap: int | None = None
    side: int | None = None
    width: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HCaptionSet", pset)
        if self.cap_full_size is not None:
            s.CapFullSize = self.cap_full_size
        if self.gap is not None:
            s.Gap = self.gap
        if self.side is not None:
            s.Side = self.side
        if self.width is not None:
            s.Width = self.width


class HCaptureEndSet(HasHSet, Protocol):
    """HParameterSet.HCaptureEnd 의 셋 Protocol."""

    BeginX: int
    BeginY: int
    EndX: int
    EndY: int
    Format: int
    PageNum: int
    Path: str


@dataclass
class CaptureEnd(ParameterAction):
    """화면 캡처 영역을 지정해 이미지로 저장한다."""

    action_id: ClassVar[str] = "CaptureEnd"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HCaptureEnd"
    begin_x: int | None = None
    begin_y: int | None = None
    end_x: int | None = None
    end_y: int | None = None
    format: int | None = None
    page_num: int | None = None
    path: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HCaptureEndSet", pset)
        if self.begin_x is not None:
            s.BeginX = self.begin_x
        if self.begin_y is not None:
            s.BeginY = self.begin_y
        if self.end_x is not None:
            s.EndX = self.end_x
        if self.end_y is not None:
            s.EndY = self.end_y
        if self.format is not None:
            s.Format = self.format
        if self.page_num is not None:
            s.PageNum = self.page_num
        if self.path is not None:
            s.Path = self.path


class HCertDRMSet(HasHSet, Protocol):
    """HParameterSet.HCertDRM 의 셋 Protocol."""

    EndDate: int
    LimitCopy: int
    LimitPrint: int
    SenderCertEndDate: str
    SenderCertIssuer: str
    SenderCertUsage: str
    SenderPrivateInfo: str
    SenderPrivateKey: str
    SenderPublicKey: str
    SetDate: int
    StartDate: int


@dataclass
class CertDRM(ParameterAction):
    """인증서 기반 DRM(문서 보안) 정보를 설정한다."""

    action_id: ClassVar[str] = "CertDRM"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HCertDRM"
    end_date: int | None = None
    limit_copy: int | None = None
    limit_print: int | None = None
    sender_cert_end_date: str | None = None
    sender_cert_issuer: str | None = None
    sender_cert_usage: str | None = None
    sender_private_info: str | None = None
    sender_private_key: str | None = None
    sender_public_key: str | None = None
    set_date: int | None = None
    start_date: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HCertDRMSet", pset)
        if self.end_date is not None:
            s.EndDate = self.end_date
        if self.limit_copy is not None:
            s.LimitCopy = self.limit_copy
        if self.limit_print is not None:
            s.LimitPrint = self.limit_print
        if self.sender_cert_end_date is not None:
            s.SenderCertEndDate = self.sender_cert_end_date
        if self.sender_cert_issuer is not None:
            s.SenderCertIssuer = self.sender_cert_issuer
        if self.sender_cert_usage is not None:
            s.SenderCertUsage = self.sender_cert_usage
        if self.sender_private_info is not None:
            s.SenderPrivateInfo = self.sender_private_info
        if self.sender_private_key is not None:
            s.SenderPrivateKey = self.sender_private_key
        if self.sender_public_key is not None:
            s.SenderPublicKey = self.sender_public_key
        if self.set_date is not None:
            s.SetDate = self.set_date
        if self.start_date is not None:
            s.StartDate = self.start_date


class HCharShapeSet(HasHSet, Protocol):
    """HParameterSet.HCharShape 의 셋 Protocol."""

    Bold: int
    DiacSymMark: int
    Emboss: int
    Engrave: int
    FaceNameHangul: str
    FaceNameHanja: str
    FaceNameJapanese: str
    FaceNameLatin: str
    FaceNameOther: str
    FaceNameSymbol: str
    FaceNameUser: str
    FontTypeHangul: int
    FontTypeHanja: int
    FontTypeJapanese: int
    FontTypeLatin: int
    FontTypeOther: int
    FontTypeSymbol: int
    FontTypeUser: int
    Height: int
    Italic: int
    OffsetHangul: int
    OffsetHanja: int
    OffsetJapanese: int
    OffsetLatin: int
    OffsetOther: int
    OffsetSymbol: int
    OffsetUser: int
    OutLineType: int
    RatioHangul: int
    RatioHanja: int
    RatioJapanese: int
    RatioLatin: int
    RatioOther: int
    RatioSymbol: int
    RatioUser: int
    ShadeColor: int
    ShadowColor: int
    ShadowOffsetX: int
    ShadowOffsetY: int
    ShadowType: int
    SizeHangul: int
    SizeHanja: int
    SizeJapanese: int
    SizeLatin: int
    SizeOther: int
    SizeSymbol: int
    SizeUser: int
    SmallCaps: int
    SpacingHangul: int
    SpacingHanja: int
    SpacingJapanese: int
    SpacingLatin: int
    SpacingOther: int
    SpacingSymbol: int
    SpacingUser: int
    StrikeOutColor: int
    StrikeOutShape: int
    StrikeOutType: int
    SubScript: int
    SuperScript: int
    TextColor: int
    UnderlineColor: int
    UnderlineShape: int
    UnderlineType: int
    UseFontSpace: int
    UseKerning: int


@dataclass
class CharShape(ParameterAction):
    """글자 모양(글꼴/크기/색/장평/자간 등)을 설정한다."""

    action_id: ClassVar[str] = "CharShape"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HCharShape"
    bold: int | None = None
    diac_sym_mark: int | None = None
    emboss: int | None = None
    engrave: int | None = None
    face_name_hangul: str | None = None
    face_name_hanja: str | None = None
    face_name_japanese: str | None = None
    face_name_latin: str | None = None
    face_name_other: str | None = None
    face_name_symbol: str | None = None
    face_name_user: str | None = None
    font_type_hangul: int | None = None
    font_type_hanja: int | None = None
    font_type_japanese: int | None = None
    font_type_latin: int | None = None
    font_type_other: int | None = None
    font_type_symbol: int | None = None
    font_type_user: int | None = None
    height: int | None = None
    italic: int | None = None
    offset_hangul: int | None = None
    offset_hanja: int | None = None
    offset_japanese: int | None = None
    offset_latin: int | None = None
    offset_other: int | None = None
    offset_symbol: int | None = None
    offset_user: int | None = None
    out_line_type: int | None = None
    ratio_hangul: int | None = None
    ratio_hanja: int | None = None
    ratio_japanese: int | None = None
    ratio_latin: int | None = None
    ratio_other: int | None = None
    ratio_symbol: int | None = None
    ratio_user: int | None = None
    shade_color: int | None = None
    shadow_color: int | None = None
    shadow_offset_x: int | None = None
    shadow_offset_y: int | None = None
    shadow_type: int | None = None
    size_hangul: int | None = None
    size_hanja: int | None = None
    size_japanese: int | None = None
    size_latin: int | None = None
    size_other: int | None = None
    size_symbol: int | None = None
    size_user: int | None = None
    small_caps: int | None = None
    spacing_hangul: int | None = None
    spacing_hanja: int | None = None
    spacing_japanese: int | None = None
    spacing_latin: int | None = None
    spacing_other: int | None = None
    spacing_symbol: int | None = None
    spacing_user: int | None = None
    strike_out_color: int | None = None
    strike_out_shape: int | None = None
    strike_out_type: int | None = None
    sub_script: int | None = None
    super_script: int | None = None
    text_color: int | None = None
    underline_color: int | None = None
    underline_shape: int | None = None
    underline_type: int | None = None
    use_font_space: int | None = None
    use_kerning: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HCharShapeSet", pset)
        if self.bold is not None:
            s.Bold = self.bold
        if self.diac_sym_mark is not None:
            s.DiacSymMark = self.diac_sym_mark
        if self.emboss is not None:
            s.Emboss = self.emboss
        if self.engrave is not None:
            s.Engrave = self.engrave
        if self.face_name_hangul is not None:
            s.FaceNameHangul = self.face_name_hangul
        if self.face_name_hanja is not None:
            s.FaceNameHanja = self.face_name_hanja
        if self.face_name_japanese is not None:
            s.FaceNameJapanese = self.face_name_japanese
        if self.face_name_latin is not None:
            s.FaceNameLatin = self.face_name_latin
        if self.face_name_other is not None:
            s.FaceNameOther = self.face_name_other
        if self.face_name_symbol is not None:
            s.FaceNameSymbol = self.face_name_symbol
        if self.face_name_user is not None:
            s.FaceNameUser = self.face_name_user
        if self.font_type_hangul is not None:
            s.FontTypeHangul = self.font_type_hangul
        if self.font_type_hanja is not None:
            s.FontTypeHanja = self.font_type_hanja
        if self.font_type_japanese is not None:
            s.FontTypeJapanese = self.font_type_japanese
        if self.font_type_latin is not None:
            s.FontTypeLatin = self.font_type_latin
        if self.font_type_other is not None:
            s.FontTypeOther = self.font_type_other
        if self.font_type_symbol is not None:
            s.FontTypeSymbol = self.font_type_symbol
        if self.font_type_user is not None:
            s.FontTypeUser = self.font_type_user
        if self.height is not None:
            s.Height = self.height
        if self.italic is not None:
            s.Italic = self.italic
        if self.offset_hangul is not None:
            s.OffsetHangul = self.offset_hangul
        if self.offset_hanja is not None:
            s.OffsetHanja = self.offset_hanja
        if self.offset_japanese is not None:
            s.OffsetJapanese = self.offset_japanese
        if self.offset_latin is not None:
            s.OffsetLatin = self.offset_latin
        if self.offset_other is not None:
            s.OffsetOther = self.offset_other
        if self.offset_symbol is not None:
            s.OffsetSymbol = self.offset_symbol
        if self.offset_user is not None:
            s.OffsetUser = self.offset_user
        if self.out_line_type is not None:
            s.OutLineType = self.out_line_type
        if self.ratio_hangul is not None:
            s.RatioHangul = self.ratio_hangul
        if self.ratio_hanja is not None:
            s.RatioHanja = self.ratio_hanja
        if self.ratio_japanese is not None:
            s.RatioJapanese = self.ratio_japanese
        if self.ratio_latin is not None:
            s.RatioLatin = self.ratio_latin
        if self.ratio_other is not None:
            s.RatioOther = self.ratio_other
        if self.ratio_symbol is not None:
            s.RatioSymbol = self.ratio_symbol
        if self.ratio_user is not None:
            s.RatioUser = self.ratio_user
        if self.shade_color is not None:
            s.ShadeColor = self.shade_color
        if self.shadow_color is not None:
            s.ShadowColor = self.shadow_color
        if self.shadow_offset_x is not None:
            s.ShadowOffsetX = self.shadow_offset_x
        if self.shadow_offset_y is not None:
            s.ShadowOffsetY = self.shadow_offset_y
        if self.shadow_type is not None:
            s.ShadowType = self.shadow_type
        if self.size_hangul is not None:
            s.SizeHangul = self.size_hangul
        if self.size_hanja is not None:
            s.SizeHanja = self.size_hanja
        if self.size_japanese is not None:
            s.SizeJapanese = self.size_japanese
        if self.size_latin is not None:
            s.SizeLatin = self.size_latin
        if self.size_other is not None:
            s.SizeOther = self.size_other
        if self.size_symbol is not None:
            s.SizeSymbol = self.size_symbol
        if self.size_user is not None:
            s.SizeUser = self.size_user
        if self.small_caps is not None:
            s.SmallCaps = self.small_caps
        if self.spacing_hangul is not None:
            s.SpacingHangul = self.spacing_hangul
        if self.spacing_hanja is not None:
            s.SpacingHanja = self.spacing_hanja
        if self.spacing_japanese is not None:
            s.SpacingJapanese = self.spacing_japanese
        if self.spacing_latin is not None:
            s.SpacingLatin = self.spacing_latin
        if self.spacing_other is not None:
            s.SpacingOther = self.spacing_other
        if self.spacing_symbol is not None:
            s.SpacingSymbol = self.spacing_symbol
        if self.spacing_user is not None:
            s.SpacingUser = self.spacing_user
        if self.strike_out_color is not None:
            s.StrikeOutColor = self.strike_out_color
        if self.strike_out_shape is not None:
            s.StrikeOutShape = self.strike_out_shape
        if self.strike_out_type is not None:
            s.StrikeOutType = self.strike_out_type
        if self.sub_script is not None:
            s.SubScript = self.sub_script
        if self.super_script is not None:
            s.SuperScript = self.super_script
        if self.text_color is not None:
            s.TextColor = self.text_color
        if self.underline_color is not None:
            s.UnderlineColor = self.underline_color
        if self.underline_shape is not None:
            s.UnderlineShape = self.underline_shape
        if self.underline_type is not None:
            s.UnderlineType = self.underline_type
        if self.use_font_space is not None:
            s.UseFontSpace = self.use_font_space
        if self.use_kerning is not None:
            s.UseKerning = self.use_kerning


class HChartObjShapeSet(HasHSet, Protocol):
    """HParameterSet.HChartObjShape 의 셋 Protocol."""

    ChartDataDialogDisable: int
    ChartGroup: int
    ChartIndex: int


@dataclass
class ChartObjShape(ParameterAction):
    """차트 개체 모양/속성을 설정한다."""

    action_id: ClassVar[str] = "ChartObjShape"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HChartObjShape"
    chart_data_dialog_disable: int | None = None
    chart_group: int | None = None
    chart_index: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HChartObjShapeSet", pset)
        if self.chart_data_dialog_disable is not None:
            s.ChartDataDialogDisable = self.chart_data_dialog_disable
        if self.chart_group is not None:
            s.ChartGroup = self.chart_group
        if self.chart_index is not None:
            s.ChartIndex = self.chart_index


class HCodeTableSet(HasHSet, Protocol):
    """HParameterSet.HCodeTable 의 셋 Protocol."""

    Text: str


@dataclass
class CodeTable(ParameterAction):
    """코드(문자표) 입력 텍스트를 설정한다."""

    action_id: ClassVar[str] = "CodeTable"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HCodeTable"
    text: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HCodeTableSet", pset)
        if self.text is not None:
            s.Text = self.text


class HColDefSet(HasHSet, Protocol):
    """HParameterSet.HColDef 의 셋 Protocol."""

    Count: int
    Layout: int
    LineColor: int
    LineType: int
    LineWidth: int
    SameGap: int
    SameSize: int
    type: int


@dataclass
class ColDef(ParameterAction):
    """단(다단) 정의(개수/구분선/간격 등)를 설정한다."""

    action_id: ClassVar[str] = "ColDef"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HColDef"
    count: int | None = None
    layout: int | None = None
    line_color: int | None = None
    line_type: int | None = None
    line_width: int | None = None
    same_gap: int | None = None
    same_size: int | None = None
    type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HColDefSet", pset)
        if self.count is not None:
            s.Count = self.count
        if self.layout is not None:
            s.Layout = self.layout
        if self.line_color is not None:
            s.LineColor = self.line_color
        if self.line_type is not None:
            s.LineType = self.line_type
        if self.line_width is not None:
            s.LineWidth = self.line_width
        if self.same_gap is not None:
            s.SameGap = self.same_gap
        if self.same_size is not None:
            s.SameSize = self.same_size
        if self.type is not None:
            s.type = self.type


class HCommPermissionSet(HasHSet, Protocol):
    """HParameterSet.HCommPermission 의 셋 Protocol."""


@dataclass
class CommPermission(ParameterAction):
    """공통 권한(배포용 문서 권한)을 설정한다."""

    action_id: ClassVar[str] = "CommPermission"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HCommPermission"

    def fill(self, pset: object) -> None: ...


class HCompatibleDocumentSet(HasHSet, Protocol):
    """HParameterSet.HCompatibleDocument 의 셋 Protocol."""

    CurrentVersion: int
    Default: int
    TargetProgram: int


@dataclass
class CompatibleDocument(ParameterAction):
    """문서 호환(대상 프로그램/버전) 설정을 적용한다."""

    action_id: ClassVar[str] = (
        "CompatibleDocument"  # TODO: 런타임 검증 (셋명 기반 추정)
    )
    set_name: ClassVar[str] = "HCompatibleDocument"
    current_version: int | None = None
    default: int | None = None
    target_program: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HCompatibleDocumentSet", pset)
        if self.current_version is not None:
            s.CurrentVersion = self.current_version
        if self.default is not None:
            s.Default = self.default
        if self.target_program is not None:
            s.TargetProgram = self.target_program
