"""기타 액션 입력 빌더 (격자, 머리말/꼬리말, 하이퍼링크, 상용구, 라벨 등)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar, Protocol, cast

from .._com import HasHSet
from .base import ParameterAction


class HGridInfoSet(HasHSet, Protocol):
    """HParameterSet.HGridInfo 의 셋 Protocol."""

    Align: int
    HorzAlign: int
    HorzRange: int
    HorzSpan: int
    Method: int
    VertAlign: int
    VertRange: int
    VertSpan: int
    ViewLine: int
    ZOrder: int
    show: int
    type: int


@dataclass
class GridInfo(ParameterAction):
    """격자(그리드) 정보를 설정한다.

    동일 셋을 쓰는 다른 액션: ViewShowGrid
    """

    action_id: ClassVar[str] = "ViewGridOption"  # 공식 문서 확인 (ActionObject.pdf)
    set_name: ClassVar[str] = "HGridInfo"
    align: int | None = None
    horz_align: int | None = None
    horz_range: int | None = None
    horz_span: int | None = None
    method: int | None = None
    vert_align: int | None = None
    vert_range: int | None = None
    vert_span: int | None = None
    view_line: int | None = None
    z_order: int | None = None
    show: int | None = None
    type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HGridInfoSet", pset)
        if self.align is not None:
            s.Align = self.align
        if self.horz_align is not None:
            s.HorzAlign = self.horz_align
        if self.horz_range is not None:
            s.HorzRange = self.horz_range
        if self.horz_span is not None:
            s.HorzSpan = self.horz_span
        if self.method is not None:
            s.Method = self.method
        if self.vert_align is not None:
            s.VertAlign = self.vert_align
        if self.vert_range is not None:
            s.VertRange = self.vert_range
        if self.vert_span is not None:
            s.VertSpan = self.vert_span
        if self.view_line is not None:
            s.ViewLine = self.view_line
        if self.z_order is not None:
            s.ZOrder = self.z_order
        if self.show is not None:
            s.show = self.show
        if self.type is not None:
            s.type = self.type


class HHeaderFooterSet(HasHSet, Protocol):
    """HParameterSet.HHeaderFooter 의 셋 Protocol."""

    type: int


@dataclass
class HeaderFooter(ParameterAction):
    """머리말/꼬리말 종류를 설정한다."""

    action_id: ClassVar[str] = "HeaderFooter"
    set_name: ClassVar[str] = "HHeaderFooter"
    type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HHeaderFooterSet", pset)
        if self.type is not None:
            s.type = self.type


class HHncMessageBoxSet(HasHSet, Protocol):
    """HParameterSet.HHncMessageBox 의 셋 Protocol."""

    Caption: str
    Flag: int
    Result: int
    string: str


@dataclass
class HncMessageBox(ParameterAction):
    """한컴 메시지 박스를 표시한다."""

    action_id: ClassVar[str] = "MessageBox"  # 공식 문서 확인 (ActionObject.pdf)
    set_name: ClassVar[str] = "HHncMessageBox"
    caption: str | None = None
    flag: int | None = None
    result: int | None = None
    string: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HHncMessageBoxSet", pset)
        if self.caption is not None:
            s.Caption = self.caption
        if self.flag is not None:
            s.Flag = self.flag
        if self.result is not None:
            s.Result = self.result
        if self.string is not None:
            s.string = self.string


class HHtmlPlusExportSet(HasHSet, Protocol):
    """HParameterSet.HHtmlPlusExport 의 셋 Protocol."""

    HtmlExportType: int


@dataclass
class HtmlPlusExport(ParameterAction):
    """HTML+ 내보내기 형식을 설정한다."""

    # TODO: 미검증 — 공식 문서에 없음, CreateAction 프로브 필요
    action_id: ClassVar[str] = "HtmlPlusExport"
    set_name: ClassVar[str] = "HHtmlPlusExport"
    html_export_type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HHtmlPlusExportSet", pset)
        if self.html_export_type is not None:
            s.HtmlExportType = self.html_export_type


class HHyperLinkSet(HasHSet, Protocol):
    """HParameterSet.HHyperLink 의 셋 Protocol."""

    Command: str
    DirectInsert: int
    NoLInk: int
    ShapeObject: int
    Text: str


@dataclass
class HyperLink(ParameterAction):
    """하이퍼링크를 삽입한다.

    동일 셋을 쓰는 다른 액션: Hyperlink, ModifyHyperlink
    """

    action_id: ClassVar[str] = "InsertHyperlink"  # 공식 문서 확인 (ActionObject.pdf)
    set_name: ClassVar[str] = "HHyperLink"
    command: str | None = None
    direct_insert: int | None = None
    no_l_ink: int | None = None
    shape_object: int | None = None
    text: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HHyperLinkSet", pset)
        if self.command is not None:
            s.Command = self.command
        if self.direct_insert is not None:
            s.DirectInsert = self.direct_insert
        if self.no_l_ink is not None:
            s.NoLInk = self.no_l_ink
        if self.shape_object is not None:
            s.ShapeObject = self.shape_object
        if self.text is not None:
            s.Text = self.text


class HHyperlinkJumpSet(HasHSet, Protocol):
    """HParameterSet.HHyperlinkJump 의 셋 Protocol."""

    Source: str
    Target: str


@dataclass
class HyperlinkJump(ParameterAction):
    """하이퍼링크 대상으로 이동한다."""

    action_id: ClassVar[str] = "HyperlinkJump"  # 공식 문서 확인 — 하이퍼링크 존재 필요
    set_name: ClassVar[str] = "HHyperlinkJump"
    source: str | None = None
    target: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HHyperlinkJumpSet", pset)
        if self.source is not None:
            s.Source = self.source
        if self.target is not None:
            s.Target = self.target


class HIdiomSet(HasHSet, Protocol):
    """HParameterSet.HIdiom 의 셋 Protocol."""

    BlockMode: int
    EndFlags: int
    EndIistID: int
    EndParaID: int
    EndPos: int
    InputText: str
    InputType: int
    StartFlags: int
    StartIistID: int
    StartParaID: int
    StartPos: int


@dataclass
class Idiom(ParameterAction):
    """상용구를 입력한다."""

    action_id: ClassVar[str] = "Idiom"
    set_name: ClassVar[str] = "HIdiom"
    block_mode: int | None = None
    end_flags: int | None = None
    end_iist_id: int | None = None
    end_para_id: int | None = None
    end_pos: int | None = None
    input_text: str | None = None
    input_type: int | None = None
    start_flags: int | None = None
    start_iist_id: int | None = None
    start_para_id: int | None = None
    start_pos: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HIdiomSet", pset)
        if self.block_mode is not None:
            s.BlockMode = self.block_mode
        if self.end_flags is not None:
            s.EndFlags = self.end_flags
        if self.end_iist_id is not None:
            s.EndIistID = self.end_iist_id
        if self.end_para_id is not None:
            s.EndParaID = self.end_para_id
        if self.end_pos is not None:
            s.EndPos = self.end_pos
        if self.input_text is not None:
            s.InputText = self.input_text
        if self.input_type is not None:
            s.InputType = self.input_type
        if self.start_flags is not None:
            s.StartFlags = self.start_flags
        if self.start_iist_id is not None:
            s.StartIistID = self.start_iist_id
        if self.start_para_id is not None:
            s.StartParaID = self.start_para_id
        if self.start_pos is not None:
            s.StartPos = self.start_pos


class HIndexMarkSet(HasHSet, Protocol):
    """HParameterSet.HIndexMark 의 셋 Protocol."""

    First: str
    Second: str


@dataclass
class IndexMark(ParameterAction):
    """찾아보기 표시를 삽입한다."""

    action_id: ClassVar[str] = "IndexMark"
    set_name: ClassVar[str] = "HIndexMark"
    first: str | None = None
    second: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HIndexMarkSet", pset)
        if self.first is not None:
            s.First = self.first
        if self.second is not None:
            s.Second = self.second


class HInternetSet(HasHSet, Protocol):
    """HParameterSet.HInternet 의 셋 Protocol."""

    OpenUrlString: str
    OpenUrlWhere: int


@dataclass
class Internet(ParameterAction):
    """인터넷 주소(URL)를 연다."""

    # TODO: 미검증 — 공식 문서에 없음, CreateAction 프로브 필요
    action_id: ClassVar[str] = "Internet"
    set_name: ClassVar[str] = "HInternet"
    open_url_string: str | None = None
    open_url_where: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HInternetSet", pset)
        if self.open_url_string is not None:
            s.OpenUrlString = self.open_url_string
        if self.open_url_where is not None:
            s.OpenUrlWhere = self.open_url_where


class HLabelSet(HasHSet, Protocol):
    """HParameterSet.HLabel 의 셋 Protocol."""

    BoxLength: int
    BoxMarginHor: int
    BoxMarginVer: int
    BoxWidth: int
    LabelCols: int
    LabelRows: int
    Landscape: int
    LeftMargin: int
    PageCnt: int
    PageLen: int
    PageWidth: int
    TextGap: int
    TopMargin: int


@dataclass
class Label(ParameterAction):
    """라벨 문서 형식을 설정한다."""

    action_id: ClassVar[str] = "LabelTemplate"  # 공식 문서 확인 (ActionObject.pdf)
    set_name: ClassVar[str] = "HLabel"
    box_length: int | None = None
    box_margin_hor: int | None = None
    box_margin_ver: int | None = None
    box_width: int | None = None
    label_cols: int | None = None
    label_rows: int | None = None
    landscape: int | None = None
    left_margin: int | None = None
    page_cnt: int | None = None
    page_len: int | None = None
    page_width: int | None = None
    text_gap: int | None = None
    top_margin: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HLabelSet", pset)
        if self.box_length is not None:
            s.BoxLength = self.box_length
        if self.box_margin_hor is not None:
            s.BoxMarginHor = self.box_margin_hor
        if self.box_margin_ver is not None:
            s.BoxMarginVer = self.box_margin_ver
        if self.box_width is not None:
            s.BoxWidth = self.box_width
        if self.label_cols is not None:
            s.LabelCols = self.label_cols
        if self.label_rows is not None:
            s.LabelRows = self.label_rows
        if self.landscape is not None:
            s.Landscape = self.landscape
        if self.left_margin is not None:
            s.LeftMargin = self.left_margin
        if self.page_cnt is not None:
            s.PageCnt = self.page_cnt
        if self.page_len is not None:
            s.PageLen = self.page_len
        if self.page_width is not None:
            s.PageWidth = self.page_width
        if self.text_gap is not None:
            s.TextGap = self.text_gap
        if self.top_margin is not None:
            s.TopMargin = self.top_margin


class HLinkDocumentSet(HasHSet, Protocol):
    """HParameterSet.HLinkDocument 의 셋 Protocol."""

    FootnoteInherit: int
    PageInherit: int
    name: str


@dataclass
class LinkDocument(ParameterAction):
    """문서를 연결(링크)한다."""

    action_id: ClassVar[str] = "LinkDocument"
    set_name: ClassVar[str] = "HLinkDocument"
    footnote_inherit: int | None = None
    page_inherit: int | None = None
    name: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HLinkDocumentSet", pset)
        if self.footnote_inherit is not None:
            s.FootnoteInherit = self.footnote_inherit
        if self.page_inherit is not None:
            s.PageInherit = self.page_inherit
        if self.name is not None:
            s.name = self.name


class HLoadUserInfoFileSet(HasHSet, Protocol):
    """HParameterSet.HLoadUserInfoFile 의 셋 Protocol."""

    DeleteCurUserInfo: int
    ExistMacroIdiomPath: int
    ExistTemplDocPath: int
    LoadBaseTemplDoc: int
    MacroIdiomPath: str
    MergeCurUserInfo: int
    SaveCurUserInfo: int
    TemplDocPath: str
    UserInfoDataFilePath: str


@dataclass
class LoadUserInfoFile(ParameterAction):
    """사용자 정보 파일을 불러온다."""

    action_id: ClassVar[str] = "ALoadUserInfoFile"  # 공식 문서 확인 (ActionObject.pdf)
    set_name: ClassVar[str] = "HLoadUserInfoFile"
    delete_cur_user_info: int | None = None
    exist_macro_idiom_path: int | None = None
    exist_templ_doc_path: int | None = None
    load_base_templ_doc: int | None = None
    macro_idiom_path: str | None = None
    merge_cur_user_info: int | None = None
    save_cur_user_info: int | None = None
    templ_doc_path: str | None = None
    user_info_data_file_path: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HLoadUserInfoFileSet", pset)
        if self.delete_cur_user_info is not None:
            s.DeleteCurUserInfo = self.delete_cur_user_info
        if self.exist_macro_idiom_path is not None:
            s.ExistMacroIdiomPath = self.exist_macro_idiom_path
        if self.exist_templ_doc_path is not None:
            s.ExistTemplDocPath = self.exist_templ_doc_path
        if self.load_base_templ_doc is not None:
            s.LoadBaseTemplDoc = self.load_base_templ_doc
        if self.macro_idiom_path is not None:
            s.MacroIdiomPath = self.macro_idiom_path
        if self.merge_cur_user_info is not None:
            s.MergeCurUserInfo = self.merge_cur_user_info
        if self.save_cur_user_info is not None:
            s.SaveCurUserInfo = self.save_cur_user_info
        if self.templ_doc_path is not None:
            s.TemplDocPath = self.templ_doc_path
        if self.user_info_data_file_path is not None:
            s.UserInfoDataFilePath = self.user_info_data_file_path
