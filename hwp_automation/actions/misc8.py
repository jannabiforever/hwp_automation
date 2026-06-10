"""기타 액션 입력 빌더 (암호, 붙여넣기, 그림, 개인정보 보호, 구역 정의 등)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar, Protocol, cast

from .._com import HasHSet
from .base import ParameterAction


class HPasswordSet(HasHSet, Protocol):
    """HParameterSet.HPassword 의 셋 Protocol."""

    Ask: int
    DialogType: int
    FullRange: int
    Level: int
    RWAsk: int
    ReadOnly: int
    ReadString: str
    WriteString: str
    string: str


@dataclass
class Password(ParameterAction):
    """문서 열기/저장 암호를 설정한다."""

    action_id: ClassVar[str] = "Password"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HPassword"
    ask: int | None = None
    dialog_type: int | None = None
    full_range: int | None = None
    level: int | None = None
    rw_ask: int | None = None
    read_only: int | None = None
    read_string: str | None = None
    write_string: str | None = None
    string: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HPasswordSet", pset)
        if self.ask is not None:
            s.Ask = self.ask
        if self.dialog_type is not None:
            s.DialogType = self.dialog_type
        if self.full_range is not None:
            s.FullRange = self.full_range
        if self.level is not None:
            s.Level = self.level
        if self.rw_ask is not None:
            s.RWAsk = self.rw_ask
        if self.read_only is not None:
            s.ReadOnly = self.read_only
        if self.read_string is not None:
            s.ReadString = self.read_string
        if self.write_string is not None:
            s.WriteString = self.write_string
        if self.string is not None:
            s.string = self.string


class HPasteHtmlSet(HasHSet, Protocol):
    """HParameterSet.HPasteHtml 의 셋 Protocol."""

    Default: int
    Format: int


@dataclass
class PasteHtml(ParameterAction):
    """HTML 형식의 내용을 붙여넣는다."""

    action_id: ClassVar[str] = "PasteHtml"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HPasteHtml"
    default: int | None = None
    format: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HPasteHtmlSet", pset)
        if self.default is not None:
            s.Default = self.default
        if self.format is not None:
            s.Format = self.format


class HPictureChangeSet(HasHSet, Protocol):
    """HParameterSet.HPictureChange 의 셋 Protocol."""

    PictureEmbed: int
    PicturePath: str


@dataclass
class PictureChange(ParameterAction):
    """그림 개체의 원본 그림을 바꾼다."""

    action_id: ClassVar[str] = "PictureChange"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HPictureChange"
    picture_embed: int | None = None
    picture_path: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HPictureChangeSet", pset)
        if self.picture_embed is not None:
            s.PictureEmbed = self.picture_embed
        if self.picture_path is not None:
            s.PicturePath = self.picture_path


class HPluginCreationSet(HasHSet, Protocol):
    """HParameterSet.HPluginCreation 의 셋 Protocol."""

    Clsid: str


@dataclass
class PluginCreation(ParameterAction):
    """플러그인(OLE) 개체를 삽입한다."""

    action_id: ClassVar[str] = "PluginCreation"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HPluginCreation"
    clsid: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HPluginCreationSet", pset)
        if self.clsid is not None:
            s.Clsid = self.clsid


class HPreferenceSet(HasHSet, Protocol):
    """HParameterSet.HPreference 의 셋 Protocol."""

    ApplyForbidden: int
    ApplyLinkAttr: int
    EndForbiddenStr: str
    HwpxFormatDefaults: int
    PasteObjectAsPicture: int
    ShowSinglePage: int
    StartForbiddenStr: str
    UsePageLayout: int


@dataclass
class Preference(ParameterAction):
    """문서/편집 환경 설정을 지정한다."""

    action_id: ClassVar[str] = "Preference"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HPreference"
    apply_forbidden: int | None = None
    apply_link_attr: int | None = None
    end_forbidden_str: str | None = None
    hwpx_format_defaults: int | None = None
    paste_object_as_picture: int | None = None
    show_single_page: int | None = None
    start_forbidden_str: str | None = None
    use_page_layout: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HPreferenceSet", pset)
        if self.apply_forbidden is not None:
            s.ApplyForbidden = self.apply_forbidden
        if self.apply_link_attr is not None:
            s.ApplyLinkAttr = self.apply_link_attr
        if self.end_forbidden_str is not None:
            s.EndForbiddenStr = self.end_forbidden_str
        if self.hwpx_format_defaults is not None:
            s.HwpxFormatDefaults = self.hwpx_format_defaults
        if self.paste_object_as_picture is not None:
            s.PasteObjectAsPicture = self.paste_object_as_picture
        if self.show_single_page is not None:
            s.ShowSinglePage = self.show_single_page
        if self.start_forbidden_str is not None:
            s.StartForbiddenStr = self.start_forbidden_str
        if self.use_page_layout is not None:
            s.UsePageLayout = self.use_page_layout


class HPrivateInfoSecuritySet(HasHSet, Protocol):
    """HParameterSet.HPrivateInfoSecurity 의 셋 Protocol."""

    Account: int
    Address: int
    Birthday: int
    ChangePassword: str
    Command: str
    Credit: int
    DelHyperlink: int
    Email: int
    Encrypted: int
    Etc: int
    ForeignerNo: int
    IPAddress: int
    InfoType: int
    License: int
    MarkChar: int
    MarkCharType: int
    NoMessageBox: int
    Passport: int
    Password: str
    PasswordOnOff: int
    Pattern: str
    Resident: int
    Telephone: int
    UnregistPattern: int
    UserDef: int


@dataclass
class PrivateInfoSecurity(ParameterAction):
    """개인 정보 보호(검색/가림) 옵션을 설정한다."""

    action_id: ClassVar[str] = (
        "PrivateInfoSecurity"  # TODO: 런타임 검증 (셋명 기반 추정)
    )
    set_name: ClassVar[str] = "HPrivateInfoSecurity"
    account: int | None = None
    address: int | None = None
    birthday: int | None = None
    change_password: str | None = None
    command: str | None = None
    credit: int | None = None
    del_hyperlink: int | None = None
    email: int | None = None
    encrypted: int | None = None
    etc: int | None = None
    foreigner_no: int | None = None
    ip_address: int | None = None
    info_type: int | None = None
    license: int | None = None
    mark_char: int | None = None
    mark_char_type: int | None = None
    no_message_box: int | None = None
    passport: int | None = None
    password: str | None = None
    password_on_off: int | None = None
    pattern: str | None = None
    resident: int | None = None
    telephone: int | None = None
    unregist_pattern: int | None = None
    user_def: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HPrivateInfoSecuritySet", pset)
        if self.account is not None:
            s.Account = self.account
        if self.address is not None:
            s.Address = self.address
        if self.birthday is not None:
            s.Birthday = self.birthday
        if self.change_password is not None:
            s.ChangePassword = self.change_password
        if self.command is not None:
            s.Command = self.command
        if self.credit is not None:
            s.Credit = self.credit
        if self.del_hyperlink is not None:
            s.DelHyperlink = self.del_hyperlink
        if self.email is not None:
            s.Email = self.email
        if self.encrypted is not None:
            s.Encrypted = self.encrypted
        if self.etc is not None:
            s.Etc = self.etc
        if self.foreigner_no is not None:
            s.ForeignerNo = self.foreigner_no
        if self.ip_address is not None:
            s.IPAddress = self.ip_address
        if self.info_type is not None:
            s.InfoType = self.info_type
        if self.license is not None:
            s.License = self.license
        if self.mark_char is not None:
            s.MarkChar = self.mark_char
        if self.mark_char_type is not None:
            s.MarkCharType = self.mark_char_type
        if self.no_message_box is not None:
            s.NoMessageBox = self.no_message_box
        if self.passport is not None:
            s.Passport = self.passport
        if self.password is not None:
            s.Password = self.password
        if self.password_on_off is not None:
            s.PasswordOnOff = self.password_on_off
        if self.pattern is not None:
            s.Pattern = self.pattern
        if self.resident is not None:
            s.Resident = self.resident
        if self.telephone is not None:
            s.Telephone = self.telephone
        if self.unregist_pattern is not None:
            s.UnregistPattern = self.unregist_pattern
        if self.user_def is not None:
            s.UserDef = self.user_def


class HPronounceInfoSet(HasHSet, Protocol):
    """HParameterSet.HPronounceInfo 의 셋 Protocol."""

    FontName: str
    Hanja: int
    Heterography: int
    Japanese: int
    Position: int
    TextColor: int
    TextSize: int
    show: int


@dataclass
class PronounceInfo(ParameterAction):
    """덧말(발음 표기) 정보를 설정한다."""

    action_id: ClassVar[str] = "PronounceInfo"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HPronounceInfo"
    font_name: str | None = None
    hanja: int | None = None
    heterography: int | None = None
    japanese: int | None = None
    position: int | None = None
    text_color: int | None = None
    text_size: int | None = None
    show: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HPronounceInfoSet", pset)
        if self.font_name is not None:
            s.FontName = self.font_name
        if self.hanja is not None:
            s.Hanja = self.hanja
        if self.heterography is not None:
            s.Heterography = self.heterography
        if self.japanese is not None:
            s.Japanese = self.japanese
        if self.position is not None:
            s.Position = self.position
        if self.text_color is not None:
            s.TextColor = self.text_color
        if self.text_size is not None:
            s.TextSize = self.text_size
        if self.show is not None:
            s.show = self.show


class HRangeTagShapeSet(HasHSet, Protocol):
    """HParameterSet.HRangeTagShape 의 셋 Protocol."""

    Color: int
    Shape: int


@dataclass
class RangeTagShape(ParameterAction):
    """구간 태그의 표시 모양을 설정한다."""

    action_id: ClassVar[str] = "RangeTagShape"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HRangeTagShape"
    color: int | None = None
    shape: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HRangeTagShapeSet", pset)
        if self.color is not None:
            s.Color = self.color
        if self.shape is not None:
            s.Shape = self.shape


class HRevisionDefSet(HasHSet, Protocol):
    """HParameterSet.HRevisionDef 의 셋 Protocol."""

    BeginPos: int
    Margin: int
    SignType: int
    SubText: str


@dataclass
class RevisionDef(ParameterAction):
    """변경 추적(교정 부호) 표시를 설정한다."""

    action_id: ClassVar[str] = "RevisionDef"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HRevisionDef"
    begin_pos: int | None = None
    margin: int | None = None
    sign_type: int | None = None
    sub_text: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HRevisionDefSet", pset)
        if self.begin_pos is not None:
            s.BeginPos = self.begin_pos
        if self.margin is not None:
            s.Margin = self.margin
        if self.sign_type is not None:
            s.SignType = self.sign_type
        if self.sub_text is not None:
            s.SubText = self.sub_text


class HScriptMacroSet(HasHSet, Protocol):
    """HParameterSet.HScriptMacro 의 셋 Protocol."""

    Detail: str
    RepeatCount: int
    index: int
    name: str


@dataclass
class ScriptMacro(ParameterAction):
    """스크립트 매크로를 실행한다."""

    action_id: ClassVar[str] = "ScriptMacro"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HScriptMacro"
    detail: str | None = None
    repeat_count: int | None = None
    index: int | None = None
    name: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HScriptMacroSet", pset)
        if self.detail is not None:
            s.Detail = self.detail
        if self.repeat_count is not None:
            s.RepeatCount = self.repeat_count
        if self.index is not None:
            s.index = self.index
        if self.name is not None:
            s.name = self.name


class HScrollPosInfoSet(HasHSet, Protocol):
    """HParameterSet.HScrollPosInfo 의 셋 Protocol."""

    HorzLimitPos: int
    HorzPos: int
    VertLimitPos: int
    VertPos: int


@dataclass
class ScrollPosInfo(ParameterAction):
    """화면 스크롤 위치를 설정한다."""

    action_id: ClassVar[str] = "ScrollPosInfo"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HScrollPosInfo"
    horz_limit_pos: int | None = None
    horz_pos: int | None = None
    vert_limit_pos: int | None = None
    vert_pos: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HScrollPosInfoSet", pset)
        if self.horz_limit_pos is not None:
            s.HorzLimitPos = self.horz_limit_pos
        if self.horz_pos is not None:
            s.HorzPos = self.horz_pos
        if self.vert_limit_pos is not None:
            s.VertLimitPos = self.vert_limit_pos
        if self.vert_pos is not None:
            s.VertPos = self.vert_pos


class HSecDefSet(HasHSet, Protocol):
    """HParameterSet.HSecDef 의 셋 Protocol."""

    CharGrid: int
    EquationNumber: int
    FigureNumber: int
    FirstBorder: int
    FirstFill: int
    HideBorder: int
    HideEmptyLine: int
    HideFill: int
    HideFooter: int
    HideHeader: int
    HideMasterPage: int
    HidePageNumPos: int
    LineGrid: int
    LineNumberCountBy: int
    LineNumberDistance: int
    LineNumberRestart: int
    LineNumberStart: int
    PageNumber: int
    ShowLineNumbers: int
    SpaceBetweenColumns: int
    StartsOn: int
    TabStop: int
    TableNumber: int
    TextDirection: int
    TextVerticalWidthHead: int
    WongojiFormat: int


@dataclass
class SecDef(ParameterAction):
    """구역(섹션) 정의를 설정한다."""

    action_id: ClassVar[str] = "SecDef"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HSecDef"
    char_grid: int | None = None
    equation_number: int | None = None
    figure_number: int | None = None
    first_border: int | None = None
    first_fill: int | None = None
    hide_border: int | None = None
    hide_empty_line: int | None = None
    hide_fill: int | None = None
    hide_footer: int | None = None
    hide_header: int | None = None
    hide_master_page: int | None = None
    hide_page_num_pos: int | None = None
    line_grid: int | None = None
    line_number_count_by: int | None = None
    line_number_distance: int | None = None
    line_number_restart: int | None = None
    line_number_start: int | None = None
    page_number: int | None = None
    show_line_numbers: int | None = None
    space_between_columns: int | None = None
    starts_on: int | None = None
    tab_stop: int | None = None
    table_number: int | None = None
    text_direction: int | None = None
    text_vertical_width_head: int | None = None
    wongoji_format: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HSecDefSet", pset)
        if self.char_grid is not None:
            s.CharGrid = self.char_grid
        if self.equation_number is not None:
            s.EquationNumber = self.equation_number
        if self.figure_number is not None:
            s.FigureNumber = self.figure_number
        if self.first_border is not None:
            s.FirstBorder = self.first_border
        if self.first_fill is not None:
            s.FirstFill = self.first_fill
        if self.hide_border is not None:
            s.HideBorder = self.hide_border
        if self.hide_empty_line is not None:
            s.HideEmptyLine = self.hide_empty_line
        if self.hide_fill is not None:
            s.HideFill = self.hide_fill
        if self.hide_footer is not None:
            s.HideFooter = self.hide_footer
        if self.hide_header is not None:
            s.HideHeader = self.hide_header
        if self.hide_master_page is not None:
            s.HideMasterPage = self.hide_master_page
        if self.hide_page_num_pos is not None:
            s.HidePageNumPos = self.hide_page_num_pos
        if self.line_grid is not None:
            s.LineGrid = self.line_grid
        if self.line_number_count_by is not None:
            s.LineNumberCountBy = self.line_number_count_by
        if self.line_number_distance is not None:
            s.LineNumberDistance = self.line_number_distance
        if self.line_number_restart is not None:
            s.LineNumberRestart = self.line_number_restart
        if self.line_number_start is not None:
            s.LineNumberStart = self.line_number_start
        if self.page_number is not None:
            s.PageNumber = self.page_number
        if self.show_line_numbers is not None:
            s.ShowLineNumbers = self.show_line_numbers
        if self.space_between_columns is not None:
            s.SpaceBetweenColumns = self.space_between_columns
        if self.starts_on is not None:
            s.StartsOn = self.starts_on
        if self.tab_stop is not None:
            s.TabStop = self.tab_stop
        if self.table_number is not None:
            s.TableNumber = self.table_number
        if self.text_direction is not None:
            s.TextDirection = self.text_direction
        if self.text_vertical_width_head is not None:
            s.TextVerticalWidthHead = self.text_vertical_width_head
        if self.wongoji_format is not None:
            s.WongojiFormat = self.wongoji_format
