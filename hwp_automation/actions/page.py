"""쪽(페이지) 관련 액션."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar, Protocol, cast

from .._com import HasHSet
from .base import ParameterAction


class HPageHidingSet(HasHSet, Protocol):
    """HParameterSet.HPageHiding 의 셋 Protocol."""

    Fields: int


@dataclass
class PageHiding(ParameterAction):
    """머리말·꼬리말·쪽 번호 등의 감추기 항목을 설정한다."""

    action_id: ClassVar[str] = "PageHiding"
    set_name: ClassVar[str] = "HPageHiding"
    fields: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HPageHidingSet", pset)
        if self.fields is not None:
            s.Fields = self.fields


class HPageNumCtrlSet(HasHSet, Protocol):
    """HParameterSet.HPageNumCtrl 의 셋 Protocol."""

    PageStartsOn: int


@dataclass
class PageNumCtrl(ParameterAction):
    """새 쪽 번호의 시작 쪽(홀/짝)을 설정한다."""

    # TODO: 미검증 — 공식 문서에 없음, CreateAction 프로브 필요
    action_id: ClassVar[str] = "PageNumCtrl"
    set_name: ClassVar[str] = "HPageNumCtrl"
    page_starts_on: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HPageNumCtrlSet", pset)
        if self.page_starts_on is not None:
            s.PageStartsOn = self.page_starts_on


class HPageNumPosSet(HasHSet, Protocol):
    """HParameterSet.HPageNumPos 의 셋 Protocol."""

    DrawPos: int
    NewNumber: int
    NumberFormat: int
    PrefixChar: int
    SideChar: int
    SuffixChar: int
    UserChar: int


@dataclass
class PageNumPos(ParameterAction):
    """쪽 번호의 위치·형식·시작 번호 등을 설정한다."""

    action_id: ClassVar[str] = "PageNumPos"
    set_name: ClassVar[str] = "HPageNumPos"
    draw_pos: int | None = None
    new_number: int | None = None
    number_format: int | None = None
    prefix_char: int | None = None
    side_char: int | None = None
    suffix_char: int | None = None
    user_char: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HPageNumPosSet", pset)
        if self.draw_pos is not None:
            s.DrawPos = self.draw_pos
        if self.new_number is not None:
            s.NewNumber = self.new_number
        if self.number_format is not None:
            s.NumberFormat = self.number_format
        if self.prefix_char is not None:
            s.PrefixChar = self.prefix_char
        if self.side_char is not None:
            s.SideChar = self.side_char
        if self.suffix_char is not None:
            s.SuffixChar = self.suffix_char
        if self.user_char is not None:
            s.UserChar = self.user_char
