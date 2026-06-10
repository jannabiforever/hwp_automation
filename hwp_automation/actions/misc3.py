"""기타 액션 입력 빌더 (문단 리스트, 프레젠테이션, 구역, 세로쓰기, 한자 등)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar, Protocol, cast

from .._com import HasHSet
from .base import ParameterAction


class HListParaPosSet(HasHSet, Protocol):
    """HParameterSet.HListParaPos 의 셋 Protocol."""

    List: int
    Para: int
    pos: int


@dataclass
class ListParaPos(ParameterAction):
    """리스트/문단/글자 위치(캐럿)를 설정한다."""

    action_id: ClassVar[str] = "ListParaPos"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HListParaPos"
    list: int | None = None
    para: int | None = None
    pos: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HListParaPosSet", pset)
        if self.list is not None:
            s.List = self.list
        if self.para is not None:
            s.Para = self.para
        if self.pos is not None:
            s.pos = self.pos


class HListPropertiesSet(HasHSet, Protocol):
    """HParameterSet.HListProperties 의 셋 Protocol."""

    LineWrap: int
    MarginBottom: int
    MarginLeft: int
    MarginRight: int
    MarginTop: int
    TextDirection: int
    VertAlign: int


@dataclass
class ListProperties(ParameterAction):
    """리스트(글상자 등 내부 문단) 속성을 설정한다."""

    action_id: ClassVar[str] = "ListProperties"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HListProperties"
    line_wrap: int | None = None
    margin_bottom: int | None = None
    margin_left: int | None = None
    margin_right: int | None = None
    margin_top: int | None = None
    text_direction: int | None = None
    vert_align: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HListPropertiesSet", pset)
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


class HPresentationSet(HasHSet, Protocol):
    """HParameterSet.HPresentation 의 셋 Protocol."""

    Effect: int
    InvertText: int
    ShowMode: int
    ShowPage: int
    ShowTime: int
    Sound: int


@dataclass
class Presentation(ParameterAction):
    """프레젠테이션(화면 전환) 효과를 설정한다."""

    action_id: ClassVar[str] = "Presentation"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HPresentation"
    effect: int | None = None
    invert_text: int | None = None
    show_mode: int | None = None
    show_page: int | None = None
    show_time: int | None = None
    sound: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HPresentationSet", pset)
        if self.effect is not None:
            s.Effect = self.effect
        if self.invert_text is not None:
            s.InvertText = self.invert_text
        if self.show_mode is not None:
            s.ShowMode = self.show_mode
        if self.show_page is not None:
            s.ShowPage = self.show_page
        if self.show_time is not None:
            s.ShowTime = self.show_time
        if self.sound is not None:
            s.Sound = self.sound


class HPresentationRangeSet(HasHSet, Protocol):
    """HParameterSet.HPresentationRange 의 셋 Protocol."""

    ExistPresentation: int


@dataclass
class PresentationRange(ParameterAction):
    """프레젠테이션 적용 범위(존재 여부)를 설정한다."""

    action_id: ClassVar[str] = "PresentationRange"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HPresentationRange"
    exist_presentation: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HPresentationRangeSet", pset)
        if self.exist_presentation is not None:
            s.ExistPresentation = self.exist_presentation


class HSearchAddressSet(HasHSet, Protocol):
    """HParameterSet.HSearchAddress 의 셋 Protocol (설정 필드 없음)."""


@dataclass
class SearchAddress(ParameterAction):
    """주소(찾기) 검색을 실행한다."""

    action_id: ClassVar[str] = "SearchAddress"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HSearchAddress"

    def fill(self, pset: object) -> None: ...


class HSearchForeignSet(HasHSet, Protocol):
    """HParameterSet.HSearchForeign 의 셋 Protocol (설정 필드 없음)."""


@dataclass
class SearchForeign(ParameterAction):
    """외국어(찾기) 검색을 실행한다."""

    action_id: ClassVar[str] = "SearchForeign"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HSearchForeign"

    def fill(self, pset: object) -> None: ...


class HSectionApplySet(HasHSet, Protocol):
    """HParameterSet.HSectionApply 의 셋 Protocol."""

    ApplyTo: int
    Category: int
    ConvAplly2Index: int
    index: int


@dataclass
class SectionApply(ParameterAction):
    """구역 설정을 적용한다."""

    action_id: ClassVar[str] = "SectionApply"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HSectionApply"
    apply_to: int | None = None
    category: int | None = None
    conv_aplly2_index: int | None = None
    index: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HSectionApplySet", pset)
        if self.apply_to is not None:
            s.ApplyTo = self.apply_to
        if self.category is not None:
            s.Category = self.category
        if self.conv_aplly2_index is not None:
            s.ConvAplly2Index = self.conv_aplly2_index
        if self.index is not None:
            s.index = self.index


class HSectionMasterPageSet(HasHSet, Protocol):
    """HParameterSet.HSectionMasterPage 의 셋 Protocol."""

    SectionNumber: int


@dataclass
class SectionMasterPage(ParameterAction):
    """구역 바탕쪽(마스터 페이지)을 설정한다."""

    action_id: ClassVar[str] = "SectionMasterPage"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HSectionMasterPage"
    section_number: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HSectionMasterPageSet", pset)
        if self.section_number is not None:
            s.SectionNumber = self.section_number


class HTextCtrlSet(HasHSet, Protocol):
    """HParameterSet.HTextCtrl 의 셋 Protocol (설정 필드 없음)."""


@dataclass
class TextCtrl(ParameterAction):
    """텍스트 컨트롤(개체)을 처리한다."""

    action_id: ClassVar[str] = "TextCtrl"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HTextCtrl"

    def fill(self, pset: object) -> None: ...


class HTextVerticalSet(HasHSet, Protocol):
    """HParameterSet.HTextVertical 의 셋 Protocol."""

    Landscape: int
    TextDirection: int
    TextVerticalWidthHead: int


@dataclass
class TextVertical(ParameterAction):
    """세로쓰기(텍스트 방향)를 설정한다."""

    action_id: ClassVar[str] = "TextVertical"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HTextVertical"
    landscape: int | None = None
    text_direction: int | None = None
    text_vertical_width_head: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HTextVerticalSet", pset)
        if self.landscape is not None:
            s.Landscape = self.landscape
        if self.text_direction is not None:
            s.TextDirection = self.text_direction
        if self.text_vertical_width_head is not None:
            s.TextVerticalWidthHead = self.text_vertical_width_head


class HAddHanjaWordSet(HasHSet, Protocol):
    """HParameterSet.HAddHanjaWord 의 셋 Protocol."""

    Hangul: str
    Hanja: str


@dataclass
class AddHanjaWord(ParameterAction):
    """한자 단어(한글-한자 쌍)를 사용자 사전에 추가한다."""

    action_id: ClassVar[str] = "AddHanjaWord"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HAddHanjaWord"
    hangul: str | None = None
    hanja: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HAddHanjaWordSet", pset)
        if self.hangul is not None:
            s.Hangul = self.hangul
        if self.hanja is not None:
            s.Hanja = self.hanja


class HAppStateSet(HasHSet, Protocol):
    """HParameterSet.HAppState 의 셋 Protocol."""

    AdjustPrevPictureSize: int
    CreationID: int
    CreationMode: int
    HandlerType: int
    KeyMacro: int
    Overwrite: int
    Presentation: int
    ScrMacro: int
    ZOrder: int


@dataclass
class AppState(ParameterAction):
    """애플리케이션 상태(편집 모드 등)를 설정한다."""

    action_id: ClassVar[str] = "AppState"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HAppState"
    adjust_prev_picture_size: int | None = None
    creation_id: int | None = None
    creation_mode: int | None = None
    handler_type: int | None = None
    key_macro: int | None = None
    overwrite: int | None = None
    presentation: int | None = None
    scr_macro: int | None = None
    z_order: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HAppStateSet", pset)
        if self.adjust_prev_picture_size is not None:
            s.AdjustPrevPictureSize = self.adjust_prev_picture_size
        if self.creation_id is not None:
            s.CreationID = self.creation_id
        if self.creation_mode is not None:
            s.CreationMode = self.creation_mode
        if self.handler_type is not None:
            s.HandlerType = self.handler_type
        if self.key_macro is not None:
            s.KeyMacro = self.key_macro
        if self.overwrite is not None:
            s.Overwrite = self.overwrite
        if self.presentation is not None:
            s.Presentation = self.presentation
        if self.scr_macro is not None:
            s.ScrMacro = self.scr_macro
        if self.z_order is not None:
            s.ZOrder = self.z_order
