"""기타 액션 빌더 (LunarToSolar~ParaShape).

``tools/_specs/misc7.json`` 명세에서 생성된 H* 파라미터셋 빌더 모음.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar, Protocol, cast

from .._com import HasHSet
from .base import ParameterAction


class HLunarToSolarSet(HasHSet, Protocol):
    """HParameterSet.HLunarToSolar 의 셋 Protocol."""

    Day: int
    Month: int
    Year: int


@dataclass
class LunarToSolar(ParameterAction):
    """음력 날짜를 양력으로 변환한다."""

    # TODO: 미검증 — 공식 문서에 없음, CreateAction 프로브 필요
    action_id: ClassVar[str] = "LunarToSolar"
    set_name: ClassVar[str] = "HLunarToSolar"
    day: int | None = None
    month: int | None = None
    year: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HLunarToSolarSet", pset)
        if self.day is not None:
            s.Day = self.day
        if self.month is not None:
            s.Month = self.month
        if self.year is not None:
            s.Year = self.year


class HMailMergeGenerateSet(HasHSet, Protocol):
    """HParameterSet.HMailMergeGenerate 의 셋 Protocol."""

    Continue: int
    DbfCode: int
    DbfPath: str
    Field: str
    FieldUpdate: int
    HwpId: int
    HwpPath: str
    Input: int
    NxlPath: str
    Output: int
    Subject: str
    filename: str
    type: int


@dataclass
class MailMergeGenerate(ParameterAction):
    """메일 머지를 실행해 결과 문서를 생성한다."""

    action_id: ClassVar[str] = "MailMergeGenerate"
    set_name: ClassVar[str] = "HMailMergeGenerate"
    continue_: int | None = None
    dbf_code: int | None = None
    dbf_path: str | None = None
    field: str | None = None
    field_update: int | None = None
    hwp_id: int | None = None
    hwp_path: str | None = None
    input: int | None = None
    nxl_path: str | None = None
    output: int | None = None
    subject: str | None = None
    filename: str | None = None
    type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HMailMergeGenerateSet", pset)
        if self.continue_ is not None:
            s.Continue = self.continue_
        if self.dbf_code is not None:
            s.DbfCode = self.dbf_code
        if self.dbf_path is not None:
            s.DbfPath = self.dbf_path
        if self.field is not None:
            s.Field = self.field
        if self.field_update is not None:
            s.FieldUpdate = self.field_update
        if self.hwp_id is not None:
            s.HwpId = self.hwp_id
        if self.hwp_path is not None:
            s.HwpPath = self.hwp_path
        if self.input is not None:
            s.Input = self.input
        if self.nxl_path is not None:
            s.NxlPath = self.nxl_path
        if self.output is not None:
            s.Output = self.output
        if self.subject is not None:
            s.Subject = self.subject
        if self.filename is not None:
            s.filename = self.filename
        if self.type is not None:
            s.type = self.type


class HMakeContentsSet(HasHSet, Protocol):
    """HParameterSet.HMakeContents 의 셋 Protocol."""

    AutoTabRight: int
    Hyperlink: int
    Leader: int
    Level: int
    Make: int
    OutFileName: str
    Position: int
    StyleName: str
    type: int


@dataclass
class MakeContents(ParameterAction):
    """차례(목차)를 생성한다."""

    action_id: ClassVar[str] = "MakeContents"
    set_name: ClassVar[str] = "HMakeContents"
    auto_tab_right: int | None = None
    hyperlink: int | None = None
    leader: int | None = None
    level: int | None = None
    make: int | None = None
    out_file_name: str | None = None
    position: int | None = None
    style_name: str | None = None
    type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HMakeContentsSet", pset)
        if self.auto_tab_right is not None:
            s.AutoTabRight = self.auto_tab_right
        if self.hyperlink is not None:
            s.Hyperlink = self.hyperlink
        if self.leader is not None:
            s.Leader = self.leader
        if self.level is not None:
            s.Level = self.level
        if self.make is not None:
            s.Make = self.make
        if self.out_file_name is not None:
            s.OutFileName = self.out_file_name
        if self.position is not None:
            s.Position = self.position
        if self.style_name is not None:
            s.StyleName = self.style_name
        if self.type is not None:
            s.type = self.type


class HMarkpenShapeSet(HasHSet, Protocol):
    """HParameterSet.HMarkpenShape 의 셋 Protocol."""

    Color: int


@dataclass
class MarkpenShape(ParameterAction):
    """형광펜 색상을 설정한다."""

    action_id: ClassVar[str] = "MarkPenShape"  # 공식 문서 확인 (ActionObject.pdf)
    set_name: ClassVar[str] = "HMarkpenShape"
    color: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HMarkpenShapeSet", pset)
        if self.color is not None:
            s.Color = self.color


class HMasterPageSet(HasHSet, Protocol):
    """HParameterSet.HMasterPage 의 셋 Protocol."""

    ApplyTo: int
    CopySectionNumber: int
    Duplicate: int
    Front: int
    type: int


@dataclass
class MasterPage(ParameterAction):
    """바탕쪽을 설정한다."""

    action_id: ClassVar[str] = "MasterPage"
    set_name: ClassVar[str] = "HMasterPage"
    apply_to: int | None = None
    copy_section_number: int | None = None
    duplicate: int | None = None
    front: int | None = None
    type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HMasterPageSet", pset)
        if self.apply_to is not None:
            s.ApplyTo = self.apply_to
        if self.copy_section_number is not None:
            s.CopySectionNumber = self.copy_section_number
        if self.duplicate is not None:
            s.Duplicate = self.duplicate
        if self.front is not None:
            s.Front = self.front
        if self.type is not None:
            s.type = self.type


class HMemoShapeSet(HasHSet, Protocol):
    """HParameterSet.HMemoShape 의 셋 Protocol."""

    ActiveFillColor: int
    FillColor: int
    LineColor: int
    LineType: int
    LineWidth: int
    MemoType: int
    Width: int


@dataclass
class MemoShape(ParameterAction):
    """메모 모양을 설정한다."""

    # MemoShape 액션의 캐논 셋은 SecDef (문서·CreateAction 프로브 일치).
    # 여기선 그 서브셋인 HMemoShape(메모 모양)만 다룸 — GetDefault 는 통과하나
    # Execute 동작은 round-trip 검증 필요(TODO).
    action_id: ClassVar[str] = "MemoShape"
    set_name: ClassVar[str] = "HMemoShape"
    active_fill_color: int | None = None
    fill_color: int | None = None
    line_color: int | None = None
    line_type: int | None = None
    line_width: int | None = None
    memo_type: int | None = None
    width: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HMemoShapeSet", pset)
        if self.active_fill_color is not None:
            s.ActiveFillColor = self.active_fill_color
        if self.fill_color is not None:
            s.FillColor = self.fill_color
        if self.line_color is not None:
            s.LineColor = self.line_color
        if self.line_type is not None:
            s.LineType = self.line_type
        if self.line_width is not None:
            s.LineWidth = self.line_width
        if self.memo_type is not None:
            s.MemoType = self.memo_type
        if self.width is not None:
            s.Width = self.width


class HOleCreationSet(HasHSet, Protocol):
    """HParameterSet.HOleCreation 의 셋 Protocol."""

    Aspect: int
    Clsid: str
    IconMM: int
    IconMetafile: int
    IconXext: int
    IconYext: int
    InnerOCX: int
    Path: str
    type: int


@dataclass
class OleCreation(ParameterAction):
    """OLE 개체를 생성한다.

    동일 셋(OleCreation)을 쓰는 다른 액션: InsertVoice, InsertFlash (프로브 확정).
    InsertChart 는 ChartObjShape 셋, InsertMovie 는 ShapeObject 셋이라 제외.
    """

    action_id: ClassVar[str] = "OleCreateNew"  # 공식 문서 확인 (ActionObject.pdf)
    set_name: ClassVar[str] = "HOleCreation"
    aspect: int | None = None
    clsid: str | None = None
    icon_mm: int | None = None
    icon_metafile: int | None = None
    icon_xext: int | None = None
    icon_yext: int | None = None
    inner_ocx: int | None = None
    path: str | None = None
    type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HOleCreationSet", pset)
        if self.aspect is not None:
            s.Aspect = self.aspect
        if self.clsid is not None:
            s.Clsid = self.clsid
        if self.icon_mm is not None:
            s.IconMM = self.icon_mm
        if self.icon_metafile is not None:
            s.IconMetafile = self.icon_metafile
        if self.icon_xext is not None:
            s.IconXext = self.icon_xext
        if self.icon_yext is not None:
            s.IconYext = self.icon_yext
        if self.inner_ocx is not None:
            s.InnerOCX = self.inner_ocx
        if self.path is not None:
            s.Path = self.path
        if self.type is not None:
            s.type = self.type


class HParaShapeSet(HasHSet, Protocol):
    """HParameterSet.HParaShape 의 셋 Protocol."""

    AlignType: int
    AutoSpaceEAsianEng: int
    AutoSpaceEAsianNum: int
    BorderConnect: int
    BorderOffsetBottom: int
    BorderOffsetLeft: int
    BorderOffsetRight: int
    BorderOffsetTop: int
    BorderText: int
    BreakLatinWord: int
    BreakNonLatinWord: int
    BulletID: int
    Checked: int
    Condense: int
    FontLineHeight: int
    HeadingType: int
    Indentation: int
    KeepLinesTogether: int
    KeepWithNext: int
    LeftMargin: int
    Level: int
    LineSpacing: int
    LineSpacingType: int
    LineWrap: int
    NextSpacing: int
    NumberingID: int
    PagebreakBefore: int
    PrevSpacing: int
    RightMargin: int
    SnapToGrid: int
    SuppressLineNum: int
    TailType: int
    TextAlignment: int
    TextDir: int
    WidowOrphan: int


@dataclass
class ParaShape(ParameterAction):
    """문단 모양을 설정한다.

    동일 셋을 쓰는 다른 액션: ParaNumberBullet, PutParaNumber, PutBullet, StyleParaNumberBullet
    """

    action_id: ClassVar[str] = "ParagraphShape"  # 공식 문서 확인 (ActionObject.pdf)
    set_name: ClassVar[str] = "HParaShape"
    align_type: int | None = None
    auto_space_e_asian_eng: int | None = None
    auto_space_e_asian_num: int | None = None
    border_connect: int | None = None
    border_offset_bottom: int | None = None
    border_offset_left: int | None = None
    border_offset_right: int | None = None
    border_offset_top: int | None = None
    border_text: int | None = None
    break_latin_word: int | None = None
    break_non_latin_word: int | None = None
    bullet_id: int | None = None
    checked: int | None = None
    condense: int | None = None
    font_line_height: int | None = None
    heading_type: int | None = None
    indentation: int | None = None
    keep_lines_together: int | None = None
    keep_with_next: int | None = None
    left_margin: int | None = None
    level: int | None = None
    line_spacing: int | None = None
    line_spacing_type: int | None = None
    line_wrap: int | None = None
    next_spacing: int | None = None
    numbering_id: int | None = None
    pagebreak_before: int | None = None
    prev_spacing: int | None = None
    right_margin: int | None = None
    snap_to_grid: int | None = None
    suppress_line_num: int | None = None
    tail_type: int | None = None
    text_alignment: int | None = None
    text_dir: int | None = None
    widow_orphan: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HParaShapeSet", pset)
        if self.align_type is not None:
            s.AlignType = self.align_type
        if self.auto_space_e_asian_eng is not None:
            s.AutoSpaceEAsianEng = self.auto_space_e_asian_eng
        if self.auto_space_e_asian_num is not None:
            s.AutoSpaceEAsianNum = self.auto_space_e_asian_num
        if self.border_connect is not None:
            s.BorderConnect = self.border_connect
        if self.border_offset_bottom is not None:
            s.BorderOffsetBottom = self.border_offset_bottom
        if self.border_offset_left is not None:
            s.BorderOffsetLeft = self.border_offset_left
        if self.border_offset_right is not None:
            s.BorderOffsetRight = self.border_offset_right
        if self.border_offset_top is not None:
            s.BorderOffsetTop = self.border_offset_top
        if self.border_text is not None:
            s.BorderText = self.border_text
        if self.break_latin_word is not None:
            s.BreakLatinWord = self.break_latin_word
        if self.break_non_latin_word is not None:
            s.BreakNonLatinWord = self.break_non_latin_word
        if self.bullet_id is not None:
            s.BulletID = self.bullet_id
        if self.checked is not None:
            s.Checked = self.checked
        if self.condense is not None:
            s.Condense = self.condense
        if self.font_line_height is not None:
            s.FontLineHeight = self.font_line_height
        if self.heading_type is not None:
            s.HeadingType = self.heading_type
        if self.indentation is not None:
            s.Indentation = self.indentation
        if self.keep_lines_together is not None:
            s.KeepLinesTogether = self.keep_lines_together
        if self.keep_with_next is not None:
            s.KeepWithNext = self.keep_with_next
        if self.left_margin is not None:
            s.LeftMargin = self.left_margin
        if self.level is not None:
            s.Level = self.level
        if self.line_spacing is not None:
            s.LineSpacing = self.line_spacing
        if self.line_spacing_type is not None:
            s.LineSpacingType = self.line_spacing_type
        if self.line_wrap is not None:
            s.LineWrap = self.line_wrap
        if self.next_spacing is not None:
            s.NextSpacing = self.next_spacing
        if self.numbering_id is not None:
            s.NumberingID = self.numbering_id
        if self.pagebreak_before is not None:
            s.PagebreakBefore = self.pagebreak_before
        if self.prev_spacing is not None:
            s.PrevSpacing = self.prev_spacing
        if self.right_margin is not None:
            s.RightMargin = self.right_margin
        if self.snap_to_grid is not None:
            s.SnapToGrid = self.snap_to_grid
        if self.suppress_line_num is not None:
            s.SuppressLineNum = self.suppress_line_num
        if self.tail_type is not None:
            s.TailType = self.tail_type
        if self.text_alignment is not None:
            s.TextAlignment = self.text_alignment
        if self.text_dir is not None:
            s.TextDir = self.text_dir
        if self.widow_orphan is not None:
            s.WidowOrphan = self.widow_orphan
