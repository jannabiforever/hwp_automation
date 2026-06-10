"""문자 변환 액션."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar, Protocol, cast

from .._com import HasHSet
from .base import ParameterAction


class HConvertCaseSet(HasHSet, Protocol):
    """HParameterSet.HConvertCase 의 셋 Protocol."""

    type: int


@dataclass
class ConvertCase(ParameterAction):
    """선택 영역의 영문 대소문자를 변환한다."""

    action_id: ClassVar[str] = "ConvertCase"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HConvertCase"
    type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HConvertCaseSet", pset)
        if self.type is not None:
            s.type = self.type


class HConvertFullHalfSet(HasHSet, Protocol):
    """HParameterSet.HConvertFullHalf 의 셋 Protocol."""

    Alpha: int
    Gata: int
    HGJamo: int
    Number: int
    Symbol: int
    type: int


@dataclass
class ConvertFullHalf(ParameterAction):
    """선택 영역의 전각/반각 문자를 변환한다."""

    action_id: ClassVar[str] = "ConvertFullHalf"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HConvertFullHalf"
    alpha: int | None = None
    gata: int | None = None
    hg_jamo: int | None = None
    number: int | None = None
    symbol: int | None = None
    type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HConvertFullHalfSet", pset)
        if self.alpha is not None:
            s.Alpha = self.alpha
        if self.gata is not None:
            s.Gata = self.gata
        if self.hg_jamo is not None:
            s.HGJamo = self.hg_jamo
        if self.number is not None:
            s.Number = self.number
        if self.symbol is not None:
            s.Symbol = self.symbol
        if self.type is not None:
            s.type = self.type


class HConvertHiraToGataSet(HasHSet, Protocol):
    """HParameterSet.HConvertHiraToGata 의 셋 Protocol."""

    type: int


@dataclass
class ConvertHiraToGata(ParameterAction):
    """선택 영역의 히라가나/가타카나를 변환한다."""

    action_id: ClassVar[str] = "ConvertHiraToGata"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HConvertHiraToGata"
    type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HConvertHiraToGataSet", pset)
        if self.type is not None:
            s.type = self.type


class HConvertJianFanSet(HasHSet, Protocol):
    """HParameterSet.HConvertJianFan 의 셋 Protocol."""

    type: int


@dataclass
class ConvertJianFan(ParameterAction):
    """선택 영역의 중국어 간체/번체를 변환한다."""

    action_id: ClassVar[str] = "ConvertJianFan"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HConvertJianFan"
    type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HConvertJianFanSet", pset)
        if self.type is not None:
            s.type = self.type


class HConvertToHangulSet(HasHSet, Protocol):
    """HParameterSet.HConvertToHangul 의 셋 Protocol."""

    Gata: int
    Gu: int
    Hanja: int
    HanjaHangul: int
    Hira: int
    type: int


@dataclass
class ConvertToHangul(ParameterAction):
    """선택 영역의 문자를 한글로 변환한다."""

    action_id: ClassVar[str] = "ConvertToHangul"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HConvertToHangul"
    gata: int | None = None
    gu: int | None = None
    hanja: int | None = None
    hanja_hangul: int | None = None
    hira: int | None = None
    type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HConvertToHangulSet", pset)
        if self.gata is not None:
            s.Gata = self.gata
        if self.gu is not None:
            s.Gu = self.gu
        if self.hanja is not None:
            s.Hanja = self.hanja
        if self.hanja_hangul is not None:
            s.HanjaHangul = self.hanja_hangul
        if self.hira is not None:
            s.Hira = self.hira
        if self.type is not None:
            s.type = self.type
