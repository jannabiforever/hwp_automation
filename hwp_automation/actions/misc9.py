"""기타 액션 빌더 (선택 옵션, 양음력 변환, 정렬, 맞춤법, 계산, 문서 정보, 탭/변경 추적, 번역, 사용자 명령, 버전 정보 등)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar, Protocol, cast

from .._com import HasHSet
from .base import ParameterAction


class HSelectionOptSet(HasHSet, Protocol):
    """HParameterSet.HSelectionOpt 의 셋 Protocol."""

    option: int


@dataclass
class SelectionOpt(ParameterAction):
    """선택 영역 옵션을 설정한다."""

    action_id: ClassVar[str] = "SelectionOpt"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HSelectionOpt"
    option: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HSelectionOptSet", pset)
        if self.option is not None:
            s.option = self.option


class HSolarToLunarSet(HasHSet, Protocol):
    """HParameterSet.HSolarToLunar 의 셋 Protocol."""

    Day: int
    Leap: int
    Month: int
    Year: int


@dataclass
class SolarToLunar(ParameterAction):
    """양력 날짜를 음력으로 변환한다."""

    action_id: ClassVar[str] = "SolarToLunar"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HSolarToLunar"
    day: int | None = None
    leap: int | None = None
    month: int | None = None
    year: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HSolarToLunarSet", pset)
        if self.day is not None:
            s.Day = self.day
        if self.leap is not None:
            s.Leap = self.leap
        if self.month is not None:
            s.Month = self.month
        if self.year is not None:
            s.Year = self.year


class HSortSet(HasHSet, Protocol):
    """HParameterSet.HSort 의 셋 Protocol."""

    CheckExtendYear: int
    CheckFromRear: int
    CheckJaso: int
    CheckJasoReverse: int
    DelimiterChars: str
    DelimiterType: int
    EachPara: int
    IgnoreMultiDelimiter: int
    LangOrderType: int
    YearBase: int
    fieldNumWord: int


@dataclass
class Sort(ParameterAction):
    """문단/필드를 정렬한다."""

    action_id: ClassVar[str] = "Sort"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HSort"
    check_extend_year: int | None = None
    check_from_rear: int | None = None
    check_jaso: int | None = None
    check_jaso_reverse: int | None = None
    delimiter_chars: str | None = None
    delimiter_type: int | None = None
    each_para: int | None = None
    ignore_multi_delimiter: int | None = None
    lang_order_type: int | None = None
    year_base: int | None = None
    field_num_word: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HSortSet", pset)
        if self.check_extend_year is not None:
            s.CheckExtendYear = self.check_extend_year
        if self.check_from_rear is not None:
            s.CheckFromRear = self.check_from_rear
        if self.check_jaso is not None:
            s.CheckJaso = self.check_jaso
        if self.check_jaso_reverse is not None:
            s.CheckJasoReverse = self.check_jaso_reverse
        if self.delimiter_chars is not None:
            s.DelimiterChars = self.delimiter_chars
        if self.delimiter_type is not None:
            s.DelimiterType = self.delimiter_type
        if self.each_para is not None:
            s.EachPara = self.each_para
        if self.ignore_multi_delimiter is not None:
            s.IgnoreMultiDelimiter = self.ignore_multi_delimiter
        if self.lang_order_type is not None:
            s.LangOrderType = self.lang_order_type
        if self.year_base is not None:
            s.YearBase = self.year_base
        if self.field_num_word is not None:
            s.fieldNumWord = self.field_num_word


class HSpellingCheckSet(HasHSet, Protocol):
    """HParameterSet.HSpellingCheck 의 셋 Protocol."""

    CheckStart: int
    NotifyResult: int


@dataclass
class SpellingCheck(ParameterAction):
    """맞춤법 검사를 실행한다."""

    action_id: ClassVar[str] = "SpellingCheck"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HSpellingCheck"
    check_start: int | None = None
    notify_result: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HSpellingCheckSet", pset)
        if self.check_start is not None:
            s.CheckStart = self.check_start
        if self.notify_result is not None:
            s.NotifyResult = self.notify_result


class HSumSet(HasHSet, Protocol):
    """HParameterSet.HSum 의 셋 Protocol."""

    Average: str
    Comma: int
    LineCount: str
    Method: int
    Sum: str
    option: int


@dataclass
class Sum(ParameterAction):
    """선택 영역의 합계/평균을 계산한다."""

    action_id: ClassVar[str] = "Sum"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HSum"
    average: str | None = None
    comma: int | None = None
    line_count: str | None = None
    method: int | None = None
    sum: str | None = None
    option: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HSumSet", pset)
        if self.average is not None:
            s.Average = self.average
        if self.comma is not None:
            s.Comma = self.comma
        if self.line_count is not None:
            s.LineCount = self.line_count
        if self.method is not None:
            s.Method = self.method
        if self.sum is not None:
            s.Sum = self.sum
        if self.option is not None:
            s.option = self.option


class HSummaryInfoSet(HasHSet, Protocol):
    """HParameterSet.HSummaryInfo 의 셋 Protocol."""

    Author: str
    ChangeImageExtFrom: str
    ChangeImageExtTo: str
    Characters: int
    CharactersExceptSpace: int
    Comments: str
    CopyPapers: int
    CreationTimeHigh: int
    CreationTimeLow: int
    Date: str
    DocVersion: str
    EmbedImagePath: str
    Etcetera: int
    ExtractImageBaseFileName: str
    ExtractImageExtName: str
    ExtractImagePath: str
    HanjaChar: int
    HwpVersion: str
    Keywords: str
    LastSavedBy: str
    LicenseFlag: int
    Lines: int
    ModifiedTimeHigh: int
    ModifiedTimeLow: int
    Pages: int
    Paragraphs: int
    PrintedTimeHigh: int
    PrintedTimeLow: int
    Subject: str
    Title: str
    Words: int


@dataclass
class SummaryInfo(ParameterAction):
    """문서 요약(작성자/통계/시간 등) 정보를 설정한다."""

    action_id: ClassVar[str] = "SummaryInfo"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HSummaryInfo"
    author: str | None = None
    change_image_ext_from: str | None = None
    change_image_ext_to: str | None = None
    characters: int | None = None
    characters_except_space: int | None = None
    comments: str | None = None
    copy_papers: int | None = None
    creation_time_high: int | None = None
    creation_time_low: int | None = None
    date: str | None = None
    doc_version: str | None = None
    embed_image_path: str | None = None
    etcetera: int | None = None
    extract_image_base_file_name: str | None = None
    extract_image_ext_name: str | None = None
    extract_image_path: str | None = None
    hanja_char: int | None = None
    hwp_version: str | None = None
    keywords: str | None = None
    last_saved_by: str | None = None
    license_flag: int | None = None
    lines: int | None = None
    modified_time_high: int | None = None
    modified_time_low: int | None = None
    pages: int | None = None
    paragraphs: int | None = None
    printed_time_high: int | None = None
    printed_time_low: int | None = None
    subject: str | None = None
    title: str | None = None
    words: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HSummaryInfoSet", pset)
        if self.author is not None:
            s.Author = self.author
        if self.change_image_ext_from is not None:
            s.ChangeImageExtFrom = self.change_image_ext_from
        if self.change_image_ext_to is not None:
            s.ChangeImageExtTo = self.change_image_ext_to
        if self.characters is not None:
            s.Characters = self.characters
        if self.characters_except_space is not None:
            s.CharactersExceptSpace = self.characters_except_space
        if self.comments is not None:
            s.Comments = self.comments
        if self.copy_papers is not None:
            s.CopyPapers = self.copy_papers
        if self.creation_time_high is not None:
            s.CreationTimeHigh = self.creation_time_high
        if self.creation_time_low is not None:
            s.CreationTimeLow = self.creation_time_low
        if self.date is not None:
            s.Date = self.date
        if self.doc_version is not None:
            s.DocVersion = self.doc_version
        if self.embed_image_path is not None:
            s.EmbedImagePath = self.embed_image_path
        if self.etcetera is not None:
            s.Etcetera = self.etcetera
        if self.extract_image_base_file_name is not None:
            s.ExtractImageBaseFileName = self.extract_image_base_file_name
        if self.extract_image_ext_name is not None:
            s.ExtractImageExtName = self.extract_image_ext_name
        if self.extract_image_path is not None:
            s.ExtractImagePath = self.extract_image_path
        if self.hanja_char is not None:
            s.HanjaChar = self.hanja_char
        if self.hwp_version is not None:
            s.HwpVersion = self.hwp_version
        if self.keywords is not None:
            s.Keywords = self.keywords
        if self.last_saved_by is not None:
            s.LastSavedBy = self.last_saved_by
        if self.license_flag is not None:
            s.LicenseFlag = self.license_flag
        if self.lines is not None:
            s.Lines = self.lines
        if self.modified_time_high is not None:
            s.ModifiedTimeHigh = self.modified_time_high
        if self.modified_time_low is not None:
            s.ModifiedTimeLow = self.modified_time_low
        if self.pages is not None:
            s.Pages = self.pages
        if self.paragraphs is not None:
            s.Paragraphs = self.paragraphs
        if self.printed_time_high is not None:
            s.PrintedTimeHigh = self.printed_time_high
        if self.printed_time_low is not None:
            s.PrintedTimeLow = self.printed_time_low
        if self.subject is not None:
            s.Subject = self.subject
        if self.title is not None:
            s.Title = self.title
        if self.words is not None:
            s.Words = self.words


class HTabDefSet(HasHSet, Protocol):
    """HParameterSet.HTabDef 의 셋 Protocol."""

    AutoTabLeft: int
    AutoTabRight: int


@dataclass
class TabDef(ParameterAction):
    """탭 정의(자동 탭 좌/우)를 설정한다."""

    action_id: ClassVar[str] = "TabDef"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HTabDef"
    auto_tab_left: int | None = None
    auto_tab_right: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HTabDefSet", pset)
        if self.auto_tab_left is not None:
            s.AutoTabLeft = self.auto_tab_left
        if self.auto_tab_right is not None:
            s.AutoTabRight = self.auto_tab_right


class HTrackChangeSet(HasHSet, Protocol):
    """HParameterSet.HTrackChange 의 셋 Protocol."""

    ChangeColor: int
    ChangeShape: int
    DeleteColor: int
    DeleteShape: int
    Format: int
    FormatColor: int
    FormatShape: int
    InsertColor: int
    InsertShape: int
    MemoColor: int
    MemoLine: int
    MemoWidth: int
    Tooltip: int


@dataclass
class TrackChange(ParameterAction):
    """변경 내용 추적 표시 옵션을 설정한다."""

    action_id: ClassVar[str] = "TrackChange"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HTrackChange"
    change_color: int | None = None
    change_shape: int | None = None
    delete_color: int | None = None
    delete_shape: int | None = None
    format: int | None = None
    format_color: int | None = None
    format_shape: int | None = None
    insert_color: int | None = None
    insert_shape: int | None = None
    memo_color: int | None = None
    memo_line: int | None = None
    memo_width: int | None = None
    tooltip: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HTrackChangeSet", pset)
        if self.change_color is not None:
            s.ChangeColor = self.change_color
        if self.change_shape is not None:
            s.ChangeShape = self.change_shape
        if self.delete_color is not None:
            s.DeleteColor = self.delete_color
        if self.delete_shape is not None:
            s.DeleteShape = self.delete_shape
        if self.format is not None:
            s.Format = self.format
        if self.format_color is not None:
            s.FormatColor = self.format_color
        if self.format_shape is not None:
            s.FormatShape = self.format_shape
        if self.insert_color is not None:
            s.InsertColor = self.insert_color
        if self.insert_shape is not None:
            s.InsertShape = self.insert_shape
        if self.memo_color is not None:
            s.MemoColor = self.memo_color
        if self.memo_line is not None:
            s.MemoLine = self.memo_line
        if self.memo_width is not None:
            s.MemoWidth = self.memo_width
        if self.tooltip is not None:
            s.Tooltip = self.tooltip


class HTransTranslateSet(HasHSet, Protocol):
    """HParameterSet.HTransTranslate 의 셋 Protocol."""

    TranslateApplyID: int
    TranslateApplyType: int
    TranslateRange: int
    TranslateResult: str
    TranslateSourceLang: str
    TranslateText: str
    TranslateTransLang: str


@dataclass
class TransTranslate(ParameterAction):
    """선택 텍스트를 번역한다."""

    action_id: ClassVar[str] = "TransTranslate"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HTransTranslate"
    translate_apply_id: int | None = None
    translate_apply_type: int | None = None
    translate_range: int | None = None
    translate_result: str | None = None
    translate_source_lang: str | None = None
    translate_text: str | None = None
    translate_trans_lang: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HTransTranslateSet", pset)
        if self.translate_apply_id is not None:
            s.TranslateApplyID = self.translate_apply_id
        if self.translate_apply_type is not None:
            s.TranslateApplyType = self.translate_apply_type
        if self.translate_range is not None:
            s.TranslateRange = self.translate_range
        if self.translate_result is not None:
            s.TranslateResult = self.translate_result
        if self.translate_source_lang is not None:
            s.TranslateSourceLang = self.translate_source_lang
        if self.translate_text is not None:
            s.TranslateText = self.translate_text
        if self.translate_trans_lang is not None:
            s.TranslateTransLang = self.translate_trans_lang


class HUserQCommandFileSet(HasHSet, Protocol):
    """HParameterSet.HUserQCommandFile 의 셋 Protocol."""

    LoadType: int
    Save: int
    filename: str


@dataclass
class UserQCommandFile(ParameterAction):
    """사용자 정의 명령(빠른 명령) 파일을 불러오거나 저장한다."""

    action_id: ClassVar[str] = "UserQCommandFile"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HUserQCommandFile"
    load_type: int | None = None
    save: int | None = None
    filename: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HUserQCommandFileSet", pset)
        if self.load_type is not None:
            s.LoadType = self.load_type
        if self.save is not None:
            s.Save = self.save
        if self.filename is not None:
            s.filename = self.filename


class HVersionInfoSet(HasHSet, Protocol):
    """HParameterSet.HVersionInfo 의 셋 Protocol."""

    FileDiff: int
    ItemEndIndex: int
    ItemInfoDescription: str
    ItemInfoIndex: int
    ItemInfoLock: int
    ItemInfoTimeHi: int
    ItemInfoTimeLo: int
    ItemInfoWriter: str
    ItemOverWrite: int
    ItemSaveDescription: int
    ItemStartIndex: int
    ResultMergedPath: str
    ResultOption: int
    ResultShowMemo: int
    ResultSourcePath: str
    ResultTargetPath: str
    SaveFilePath: str
    SourcePath: str
    TargetPath: str
    UsedCert: int
    UsedStanTime: int
    VersionAutoSave: int
    VersionDiffSplitView: int


@dataclass
class VersionInfo(ParameterAction):
    """문서 버전(이력) 정보를 설정한다."""

    action_id: ClassVar[str] = "VersionInfo"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HVersionInfo"
    file_diff: int | None = None
    item_end_index: int | None = None
    item_info_description: str | None = None
    item_info_index: int | None = None
    item_info_lock: int | None = None
    item_info_time_hi: int | None = None
    item_info_time_lo: int | None = None
    item_info_writer: str | None = None
    item_over_write: int | None = None
    item_save_description: int | None = None
    item_start_index: int | None = None
    result_merged_path: str | None = None
    result_option: int | None = None
    result_show_memo: int | None = None
    result_source_path: str | None = None
    result_target_path: str | None = None
    save_file_path: str | None = None
    source_path: str | None = None
    target_path: str | None = None
    used_cert: int | None = None
    used_stan_time: int | None = None
    version_auto_save: int | None = None
    version_diff_split_view: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HVersionInfoSet", pset)
        if self.file_diff is not None:
            s.FileDiff = self.file_diff
        if self.item_end_index is not None:
            s.ItemEndIndex = self.item_end_index
        if self.item_info_description is not None:
            s.ItemInfoDescription = self.item_info_description
        if self.item_info_index is not None:
            s.ItemInfoIndex = self.item_info_index
        if self.item_info_lock is not None:
            s.ItemInfoLock = self.item_info_lock
        if self.item_info_time_hi is not None:
            s.ItemInfoTimeHi = self.item_info_time_hi
        if self.item_info_time_lo is not None:
            s.ItemInfoTimeLo = self.item_info_time_lo
        if self.item_info_writer is not None:
            s.ItemInfoWriter = self.item_info_writer
        if self.item_over_write is not None:
            s.ItemOverWrite = self.item_over_write
        if self.item_save_description is not None:
            s.ItemSaveDescription = self.item_save_description
        if self.item_start_index is not None:
            s.ItemStartIndex = self.item_start_index
        if self.result_merged_path is not None:
            s.ResultMergedPath = self.result_merged_path
        if self.result_option is not None:
            s.ResultOption = self.result_option
        if self.result_show_memo is not None:
            s.ResultShowMemo = self.result_show_memo
        if self.result_source_path is not None:
            s.ResultSourcePath = self.result_source_path
        if self.result_target_path is not None:
            s.ResultTargetPath = self.result_target_path
        if self.save_file_path is not None:
            s.SaveFilePath = self.save_file_path
        if self.source_path is not None:
            s.SourcePath = self.source_path
        if self.target_path is not None:
            s.TargetPath = self.target_path
        if self.used_cert is not None:
            s.UsedCert = self.used_cert
        if self.used_stan_time is not None:
            s.UsedStanTime = self.used_stan_time
        if self.version_auto_save is not None:
            s.VersionAutoSave = self.version_auto_save
        if self.version_diff_split_view is not None:
            s.VersionDiffSplitView = self.version_diff_split_view


class HVfsAuthenticationSet(HasHSet, Protocol):
    """HParameterSet.HVfsAuthentication 의 셋 Protocol."""

    AuthenticationURL: str


@dataclass
class VfsAuthentication(ParameterAction):
    """가상 파일 시스템(VFS) 인증 정보를 설정한다."""

    action_id: ClassVar[str] = "VfsAuthentication"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HVfsAuthentication"
    authentication_url: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HVfsAuthenticationSet", pset)
        if self.authentication_url is not None:
            s.AuthenticationURL = self.authentication_url
