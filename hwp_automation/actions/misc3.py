"""기타 액션 입력 빌더 (문단 리스트, 프레젠테이션, 구역, 세로쓰기, 한자 등)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar, Protocol, cast

from .._com import HasHSet
from .base import ParameterAction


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

    action_id: ClassVar[str] = "Presentation"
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

    action_id: ClassVar[str] = "PresentationRange"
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

    # 공식 문서 확인 — 주소 검색 데이터 필요(컨텍스트 의존)
    action_id: ClassVar[str] = "SearchAddress"
    set_name: ClassVar[str] = "HSearchAddress"

    def fill(self, pset: object) -> None: ...


class HSearchForeignSet(HasHSet, Protocol):
    """HParameterSet.HSearchForeign 의 셋 Protocol (설정 필드 없음)."""


@dataclass
class SearchForeign(ParameterAction):
    """외래어 사전 검색을 실행한다.

    CreateAction 프로브: SetID 가 공백 = 파라미터셋 없는 액션. 설정 필드도 없어
    파라미터셋 없는 단순 액션(Run)으로 충분하다 — 이 빌더는 형식상 유지.
    """

    # CreateAction 프로브 확정: 액션 존재, SetID 공백(파라미터셋 없음)
    action_id: ClassVar[str] = "SearchForeign"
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
    """구역 설정을 적용한다.

    동일 셋을 쓰는 다른 액션: GetSectionApplyTo
    """

    # 공식 문서 확인 (ActionObject.pdf)
    action_id: ClassVar[str] = "GetSectionApplyString"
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

    # TODO: 미검증 — 공식 문서에 없음, CreateAction 프로브 필요
    action_id: ClassVar[str] = "SectionMasterPage"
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

    # TODO: 미검증 — 공식 문서에 없음, CreateAction 프로브 필요
    action_id: ClassVar[str] = "TextCtrl"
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

    # TODO: 미검증 — 공식 문서에 없음, CreateAction 프로브 필요
    action_id: ClassVar[str] = "TextVertical"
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

    action_id: ClassVar[str] = "AddHanjaWord"
    set_name: ClassVar[str] = "HAddHanjaWord"
    hangul: str | None = None
    hanja: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HAddHanjaWordSet", pset)
        if self.hangul is not None:
            s.Hangul = self.hangul
        if self.hanja is not None:
            s.Hanja = self.hanja
