"""기타 액션 빌더 (문서 필터/정보, 찾기·바꾸기, 자주 쓰는 구성요소, 파일 끼워넣기 등)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar, Protocol, cast

from .._com import HasHSet
from .base import ParameterAction


class HDocumentFilterDialogSet(HasHSet, Protocol):
    """HParameterSet.HDocumentFilterDialog 의 셋 Protocol."""

    DbfCodeType: int
    DbfDelSpace: int
    DbfReadType: int
    DbfRecordEnd: int
    DbfRecordNumbering: int
    DbfRecordStart: int
    DocImgSaveType: int
    FlashBackgroundColor: int
    FlashNextButton: int
    FlashNonselectImagePath: str
    FlashPageEnd: int
    FlashPageStart: int
    FlashSelectImagePath: str
    HtmlCodeType: int
    HtmlDefault: int
    HtmlFilePath: str
    HtmlSend: int
    TextCodeType: int
    TextDefault: int
    TextFilePath: str
    TextFontName: str
    TextKeepAlign: int
    TextReadType: int
    UnicodeCodeType: int
    UnicodeFilePath: str
    UnicodeKeepAlign: int


@dataclass
class DocumentFilterDialog(ParameterAction):
    """문서 입출력 필터(DBF/HTML/텍스트/유니코드/플래시) 변환 옵션을 설정한다."""

    action_id: ClassVar[str] = (
        "DocumentFilterDialog"  # TODO: 런타임 검증 (셋명 기반 추정)
    )
    set_name: ClassVar[str] = "HDocumentFilterDialog"
    dbf_code_type: int | None = None
    dbf_del_space: int | None = None
    dbf_read_type: int | None = None
    dbf_record_end: int | None = None
    dbf_record_numbering: int | None = None
    dbf_record_start: int | None = None
    doc_img_save_type: int | None = None
    flash_background_color: int | None = None
    flash_next_button: int | None = None
    flash_nonselect_image_path: str | None = None
    flash_page_end: int | None = None
    flash_page_start: int | None = None
    flash_select_image_path: str | None = None
    html_code_type: int | None = None
    html_default: int | None = None
    html_file_path: str | None = None
    html_send: int | None = None
    text_code_type: int | None = None
    text_default: int | None = None
    text_file_path: str | None = None
    text_font_name: str | None = None
    text_keep_align: int | None = None
    text_read_type: int | None = None
    unicode_code_type: int | None = None
    unicode_file_path: str | None = None
    unicode_keep_align: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HDocumentFilterDialogSet", pset)
        if self.dbf_code_type is not None:
            s.DbfCodeType = self.dbf_code_type
        if self.dbf_del_space is not None:
            s.DbfDelSpace = self.dbf_del_space
        if self.dbf_read_type is not None:
            s.DbfReadType = self.dbf_read_type
        if self.dbf_record_end is not None:
            s.DbfRecordEnd = self.dbf_record_end
        if self.dbf_record_numbering is not None:
            s.DbfRecordNumbering = self.dbf_record_numbering
        if self.dbf_record_start is not None:
            s.DbfRecordStart = self.dbf_record_start
        if self.doc_img_save_type is not None:
            s.DocImgSaveType = self.doc_img_save_type
        if self.flash_background_color is not None:
            s.FlashBackgroundColor = self.flash_background_color
        if self.flash_next_button is not None:
            s.FlashNextButton = self.flash_next_button
        if self.flash_nonselect_image_path is not None:
            s.FlashNonselectImagePath = self.flash_nonselect_image_path
        if self.flash_page_end is not None:
            s.FlashPageEnd = self.flash_page_end
        if self.flash_page_start is not None:
            s.FlashPageStart = self.flash_page_start
        if self.flash_select_image_path is not None:
            s.FlashSelectImagePath = self.flash_select_image_path
        if self.html_code_type is not None:
            s.HtmlCodeType = self.html_code_type
        if self.html_default is not None:
            s.HtmlDefault = self.html_default
        if self.html_file_path is not None:
            s.HtmlFilePath = self.html_file_path
        if self.html_send is not None:
            s.HtmlSend = self.html_send
        if self.text_code_type is not None:
            s.TextCodeType = self.text_code_type
        if self.text_default is not None:
            s.TextDefault = self.text_default
        if self.text_file_path is not None:
            s.TextFilePath = self.text_file_path
        if self.text_font_name is not None:
            s.TextFontName = self.text_font_name
        if self.text_keep_align is not None:
            s.TextKeepAlign = self.text_keep_align
        if self.text_read_type is not None:
            s.TextReadType = self.text_read_type
        if self.unicode_code_type is not None:
            s.UnicodeCodeType = self.unicode_code_type
        if self.unicode_file_path is not None:
            s.UnicodeFilePath = self.unicode_file_path
        if self.unicode_keep_align is not None:
            s.UnicodeKeepAlign = self.unicode_keep_align


class HDocumentInfoSet(HasHSet, Protocol):
    """HParameterSet.HDocumentInfo 의 셋 Protocol."""

    CurCtrl: int
    CurPara: int
    CurParaCount: int
    CurParaLen: int
    CurPos: int
    DetailCharCount: int
    DetailCurPage: int
    DetailCurPrtPage: int
    DetailInfo: int
    DetailLineCount: int
    DetailPageCount: int
    DetailWordCount: int
    RootPara: int
    RootParaCount: int
    RootPos: int
    SectionInfo: int


@dataclass
class DocumentInfo(ParameterAction):
    """현재 문서의 위치/통계 정보를 조회한다."""

    action_id: ClassVar[str] = "DocumentInfo"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HDocumentInfo"
    cur_ctrl: int | None = None
    cur_para: int | None = None
    cur_para_count: int | None = None
    cur_para_len: int | None = None
    cur_pos: int | None = None
    detail_char_count: int | None = None
    detail_cur_page: int | None = None
    detail_cur_prt_page: int | None = None
    detail_info: int | None = None
    detail_line_count: int | None = None
    detail_page_count: int | None = None
    detail_word_count: int | None = None
    root_para: int | None = None
    root_para_count: int | None = None
    root_pos: int | None = None
    section_info: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HDocumentInfoSet", pset)
        if self.cur_ctrl is not None:
            s.CurCtrl = self.cur_ctrl
        if self.cur_para is not None:
            s.CurPara = self.cur_para
        if self.cur_para_count is not None:
            s.CurParaCount = self.cur_para_count
        if self.cur_para_len is not None:
            s.CurParaLen = self.cur_para_len
        if self.cur_pos is not None:
            s.CurPos = self.cur_pos
        if self.detail_char_count is not None:
            s.DetailCharCount = self.detail_char_count
        if self.detail_cur_page is not None:
            s.DetailCurPage = self.detail_cur_page
        if self.detail_cur_prt_page is not None:
            s.DetailCurPrtPage = self.detail_cur_prt_page
        if self.detail_info is not None:
            s.DetailInfo = self.detail_info
        if self.detail_line_count is not None:
            s.DetailLineCount = self.detail_line_count
        if self.detail_page_count is not None:
            s.DetailPageCount = self.detail_page_count
        if self.detail_word_count is not None:
            s.DetailWordCount = self.detail_word_count
        if self.root_para is not None:
            s.RootPara = self.root_para
        if self.root_para_count is not None:
            s.RootParaCount = self.root_para_count
        if self.root_pos is not None:
            s.RootPos = self.root_pos
        if self.section_info is not None:
            s.SectionInfo = self.section_info


class HFindImagePathSet(HasHSet, Protocol):
    """HParameterSet.HFindImagePath 의 셋 Protocol."""

    FindImagePathFile: str
    FindImagePathFolder: str
    FindImagePathNewFolder: str
    FindImagePathType: int


@dataclass
class FindImagePath(ParameterAction):
    """그림 찾기 경로를 설정한다."""

    action_id: ClassVar[str] = "FindImagePath"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HFindImagePath"
    find_image_path_file: str | None = None
    find_image_path_folder: str | None = None
    find_image_path_new_folder: str | None = None
    find_image_path_type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFindImagePathSet", pset)
        if self.find_image_path_file is not None:
            s.FindImagePathFile = self.find_image_path_file
        if self.find_image_path_folder is not None:
            s.FindImagePathFolder = self.find_image_path_folder
        if self.find_image_path_new_folder is not None:
            s.FindImagePathNewFolder = self.find_image_path_new_folder
        if self.find_image_path_type is not None:
            s.FindImagePathType = self.find_image_path_type


class HFindReplaceSet(HasHSet, Protocol):
    """HParameterSet.HFindReplace 의 셋 Protocol."""

    AllWordForms: int
    AutoSpell: int
    Direction: int
    FindJaso: int
    FindRegExp: int
    FindString: str
    FindStyle: str
    FindTextInPicture: int
    FindType: int
    HanjaFromHangul: int
    IgnoreFindString: int
    IgnoreMessage: int
    IgnoreReplaceString: int
    MatchCase: int
    ReplaceMode: int
    ReplaceString: str
    ReplaceStyle: str
    SeveralWords: int
    UseWildCards: int
    WholeWordOnly: int


@dataclass
class FindReplace(ParameterAction):
    """문자열 찾기/바꾸기 옵션을 설정한다."""

    action_id: ClassVar[str] = "FindReplace"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HFindReplace"
    all_word_forms: int | None = None
    auto_spell: int | None = None
    direction: int | None = None
    find_jaso: int | None = None
    find_reg_exp: int | None = None
    find_string: str | None = None
    find_style: str | None = None
    find_text_in_picture: int | None = None
    find_type: int | None = None
    hanja_from_hangul: int | None = None
    ignore_find_string: int | None = None
    ignore_message: int | None = None
    ignore_replace_string: int | None = None
    match_case: int | None = None
    replace_mode: int | None = None
    replace_string: str | None = None
    replace_style: str | None = None
    several_words: int | None = None
    use_wild_cards: int | None = None
    whole_word_only: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFindReplaceSet", pset)
        if self.all_word_forms is not None:
            s.AllWordForms = self.all_word_forms
        if self.auto_spell is not None:
            s.AutoSpell = self.auto_spell
        if self.direction is not None:
            s.Direction = self.direction
        if self.find_jaso is not None:
            s.FindJaso = self.find_jaso
        if self.find_reg_exp is not None:
            s.FindRegExp = self.find_reg_exp
        if self.find_string is not None:
            s.FindString = self.find_string
        if self.find_style is not None:
            s.FindStyle = self.find_style
        if self.find_text_in_picture is not None:
            s.FindTextInPicture = self.find_text_in_picture
        if self.find_type is not None:
            s.FindType = self.find_type
        if self.hanja_from_hangul is not None:
            s.HanjaFromHangul = self.hanja_from_hangul
        if self.ignore_find_string is not None:
            s.IgnoreFindString = self.ignore_find_string
        if self.ignore_message is not None:
            s.IgnoreMessage = self.ignore_message
        if self.ignore_replace_string is not None:
            s.IgnoreReplaceString = self.ignore_replace_string
        if self.match_case is not None:
            s.MatchCase = self.match_case
        if self.replace_mode is not None:
            s.ReplaceMode = self.replace_mode
        if self.replace_string is not None:
            s.ReplaceString = self.replace_string
        if self.replace_style is not None:
            s.ReplaceStyle = self.replace_style
        if self.several_words is not None:
            s.SeveralWords = self.several_words
        if self.use_wild_cards is not None:
            s.UseWildCards = self.use_wild_cards
        if self.whole_word_only is not None:
            s.WholeWordOnly = self.whole_word_only


class HFrequentComponentSet(HasHSet, Protocol):
    """HParameterSet.HFrequentComponent 의 셋 Protocol."""

    FrequentResult: int


@dataclass
class FrequentComponent(ParameterAction):
    """자주 쓰는 구성요소 처리 결과를 조회한다."""

    action_id: ClassVar[str] = "FrequentComponent"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HFrequentComponent"
    frequent_result: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFrequentComponentSet", pset)
        if self.frequent_result is not None:
            s.FrequentResult = self.frequent_result


class HFrequentComponentDataSet(HasHSet, Protocol):
    """HParameterSet.HFrequentComponentData 의 셋 Protocol."""

    FrequentName: str
    FrequentNameOrg: str
    FrequentPath: str
    FrequentPreview: int
    FrequentPreviewStr: str
    FrequentTag: str
    FrequentType: str
    FrequentTypeOrg: str


@dataclass
class FrequentComponentData(ParameterAction):
    """자주 쓰는 구성요소 데이터를 설정한다."""

    action_id: ClassVar[str] = (
        "FrequentComponentData"  # TODO: 런타임 검증 (셋명 기반 추정)
    )
    set_name: ClassVar[str] = "HFrequentComponentData"
    frequent_name: str | None = None
    frequent_name_org: str | None = None
    frequent_path: str | None = None
    frequent_preview: int | None = None
    frequent_preview_str: str | None = None
    frequent_tag: str | None = None
    frequent_type: str | None = None
    frequent_type_org: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFrequentComponentDataSet", pset)
        if self.frequent_name is not None:
            s.FrequentName = self.frequent_name
        if self.frequent_name_org is not None:
            s.FrequentNameOrg = self.frequent_name_org
        if self.frequent_path is not None:
            s.FrequentPath = self.frequent_path
        if self.frequent_preview is not None:
            s.FrequentPreview = self.frequent_preview
        if self.frequent_preview_str is not None:
            s.FrequentPreviewStr = self.frequent_preview_str
        if self.frequent_tag is not None:
            s.FrequentTag = self.frequent_tag
        if self.frequent_type is not None:
            s.FrequentType = self.frequent_type
        if self.frequent_type_org is not None:
            s.FrequentTypeOrg = self.frequent_type_org


class HImportCellDataSet(HasHSet, Protocol):
    """HParameterSet.HImportCellData 의 셋 Protocol."""

    AutoCreateDocument: int
    Filepath: str
    RowHeader: int


@dataclass
class ImportCellData(ParameterAction):
    """외부 파일에서 셀 데이터를 가져온다."""

    action_id: ClassVar[str] = "ImportCellData"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HImportCellData"
    auto_create_document: int | None = None
    filepath: str | None = None
    row_header: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HImportCellDataSet", pset)
        if self.auto_create_document is not None:
            s.AutoCreateDocument = self.auto_create_document
        if self.filepath is not None:
            s.Filepath = self.filepath
        if self.row_header is not None:
            s.RowHeader = self.row_header


class HImportCellData_SelectedDataSet(HasHSet, Protocol):
    """HParameterSet.HImportCellData_SelectedData 의 셋 Protocol."""

    TagList: str


@dataclass
class ImportCellData_SelectedData(ParameterAction):
    """가져올 셀 데이터의 선택 항목(태그 목록)을 지정한다."""

    action_id: ClassVar[str] = (
        "ImportCellData_SelectedData"  # TODO: 런타임 검증 (셋명 기반 추정)
    )
    set_name: ClassVar[str] = "HImportCellData_SelectedData"
    tag_list: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HImportCellData_SelectedDataSet", pset)
        if self.tag_list is not None:
            s.TagList = self.tag_list


class HInsertFieldTemplateSet(HasHSet, Protocol):
    """HParameterSet.HInsertFieldTemplate 의 셋 Protocol."""

    Editable: int
    ShowSingle: int
    TemplateDirection: str
    TemplateHelp: str
    TemplateName: str
    TemplateType: int


@dataclass
class InsertFieldTemplate(ParameterAction):
    """필드 템플릿을 삽입한다."""

    action_id: ClassVar[str] = (
        "InsertFieldTemplate"  # TODO: 런타임 검증 (셋명 기반 추정)
    )
    set_name: ClassVar[str] = "HInsertFieldTemplate"
    editable: int | None = None
    show_single: int | None = None
    template_direction: str | None = None
    template_help: str | None = None
    template_name: str | None = None
    template_type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HInsertFieldTemplateSet", pset)
        if self.editable is not None:
            s.Editable = self.editable
        if self.show_single is not None:
            s.ShowSingle = self.show_single
        if self.template_direction is not None:
            s.TemplateDirection = self.template_direction
        if self.template_help is not None:
            s.TemplateHelp = self.template_help
        if self.template_name is not None:
            s.TemplateName = self.template_name
        if self.template_type is not None:
            s.TemplateType = self.template_type


class HInsertFileSet(HasHSet, Protocol):
    """HParameterSet.HInsertFile 의 셋 Protocol."""

    FileArg: str
    FileFormat: str
    KeepCharshape: int
    KeepParashape: int
    KeepSection: int
    KeepStyle: int
    MoveNextPos: int
    filename: str


@dataclass
class InsertFile(ParameterAction):
    """현재 문서에 다른 파일을 끼워 넣는다."""

    action_id: ClassVar[str] = "InsertFile"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HInsertFile"
    file_arg: str | None = None
    file_format: str | None = None
    keep_charshape: int | None = None
    keep_parashape: int | None = None
    keep_section: int | None = None
    keep_style: int | None = None
    move_next_pos: int | None = None
    filename: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HInsertFileSet", pset)
        if self.file_arg is not None:
            s.FileArg = self.file_arg
        if self.file_format is not None:
            s.FileFormat = self.file_format
        if self.keep_charshape is not None:
            s.KeepCharshape = self.keep_charshape
        if self.keep_parashape is not None:
            s.KeepParashape = self.keep_parashape
        if self.keep_section is not None:
            s.KeepSection = self.keep_section
        if self.keep_style is not None:
            s.KeepStyle = self.keep_style
        if self.move_next_pos is not None:
            s.MoveNextPos = self.move_next_pos
        if self.filename is not None:
            s.filename = self.filename


class HKeyIndicatorSet(HasHSet, Protocol):
    """HParameterSet.HKeyIndicator 의 셋 Protocol."""

    CtrlName: str
    CurrentColumn: int
    CurrentLineNo: int
    CurrentSection: int
    HorzPos: int
    PrintPageNo: int
    SecCount: int
    WriteOver: int


@dataclass
class KeyIndicator(ParameterAction):
    """상태 표시줄의 키 인디케이터 정보를 조회한다."""

    action_id: ClassVar[str] = "KeyIndicator"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HKeyIndicator"
    ctrl_name: str | None = None
    current_column: int | None = None
    current_line_no: int | None = None
    current_section: int | None = None
    horz_pos: int | None = None
    print_page_no: int | None = None
    sec_count: int | None = None
    write_over: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HKeyIndicatorSet", pset)
        if self.ctrl_name is not None:
            s.CtrlName = self.ctrl_name
        if self.current_column is not None:
            s.CurrentColumn = self.current_column
        if self.current_line_no is not None:
            s.CurrentLineNo = self.current_line_no
        if self.current_section is not None:
            s.CurrentSection = self.current_section
        if self.horz_pos is not None:
            s.HorzPos = self.horz_pos
        if self.print_page_no is not None:
            s.PrintPageNo = self.print_page_no
        if self.sec_count is not None:
            s.SecCount = self.sec_count
        if self.write_over is not None:
            s.WriteOver = self.write_over


class HKeyMacroSet(HasHSet, Protocol):
    """HParameterSet.HKeyMacro 의 셋 Protocol."""

    RepeatCount: int
    index: int
    name: str


@dataclass
class KeyMacro(ParameterAction):
    """키 매크로를 실행한다."""

    action_id: ClassVar[str] = "KeyMacro"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HKeyMacro"
    repeat_count: int | None = None
    index: int | None = None
    name: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HKeyMacroSet", pset)
        if self.repeat_count is not None:
            s.RepeatCount = self.repeat_count
        if self.index is not None:
            s.index = self.index
        if self.name is not None:
            s.name = self.name
