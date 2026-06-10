"""한자·날짜 등 입력 변환 액션."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar, Protocol, cast

from .._com import HasHSet
from .base import ParameterAction


class HInputDateStyleSet(HasHSet, Protocol):
    """HParameterSet.HInputDateStyle 의 셋 Protocol."""

    DateStyleDataForm: str
    DateStyleType: int


@dataclass
class InputDateStyle(ParameterAction):
    """커서 위치에 지정한 형식의 날짜를 입력한다."""

    action_id: ClassVar[str] = "InputDateStyle"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HInputDateStyle"
    date_style_data_form: str | None = None
    date_style_type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HInputDateStyleSet", pset)
        if self.date_style_data_form is not None:
            s.DateStyleDataForm = self.date_style_data_form
        if self.date_style_type is not None:
            s.DateStyleType = self.date_style_type


class HInputHanjaSet(HasHSet, Protocol):
    """HParameterSet.HInputHanja 의 셋 Protocol."""

    Hangul: str
    Hanja: str
    HanjaToHangul: int
    OneChar: int
    option: int


@dataclass
class InputHanja(ParameterAction):
    """한글을 한자로(또는 그 반대로) 변환해 입력한다."""

    action_id: ClassVar[str] = "InputHanja"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HInputHanja"
    hangul: str | None = None
    hanja: str | None = None
    hanja_to_hangul: int | None = None
    one_char: int | None = None
    option: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HInputHanjaSet", pset)
        if self.hangul is not None:
            s.Hangul = self.hangul
        if self.hanja is not None:
            s.Hanja = self.hanja
        if self.hanja_to_hangul is not None:
            s.HanjaToHangul = self.hanja_to_hangul
        if self.one_char is not None:
            s.OneChar = self.one_char
        if self.option is not None:
            s.option = self.option


class HInputHanjaBusuSet(HasHSet, Protocol):
    """HParameterSet.HInputHanjaBusu 의 셋 Protocol."""

    BusuString: str
    Length: int
    Mode: int
    ResultText: str
    SubText: str
    type: int


@dataclass
class InputHanjaBusu(ParameterAction):
    """부수로 한자를 찾아 입력한다."""

    action_id: ClassVar[str] = "InputHanjaBusu"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HInputHanjaBusu"
    busu_string: str | None = None
    length: int | None = None
    mode: int | None = None
    result_text: str | None = None
    sub_text: str | None = None
    type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HInputHanjaBusuSet", pset)
        if self.busu_string is not None:
            s.BusuString = self.busu_string
        if self.length is not None:
            s.Length = self.length
        if self.mode is not None:
            s.Mode = self.mode
        if self.result_text is not None:
            s.ResultText = self.result_text
        if self.sub_text is not None:
            s.SubText = self.sub_text
        if self.type is not None:
            s.type = self.type


class HInputHanjaMeanSet(HasHSet, Protocol):
    """HParameterSet.HInputHanjaMean 의 셋 Protocol."""

    MeanString: str


@dataclass
class InputHanjaMean(ParameterAction):
    """뜻과 음으로 한자를 찾아 입력한다."""

    action_id: ClassVar[str] = "InputHanjaMean"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HInputHanjaMean"
    mean_string: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HInputHanjaMeanSet", pset)
        if self.mean_string is not None:
            s.MeanString = self.mean_string
