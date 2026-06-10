"""양식 개체(폼) 액션."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar, Protocol, cast

from .._com import HasHSet
from .base import ParameterAction


class HFormObjHanjaBusuSet(HasHSet, Protocol):
    """HParameterSet.HFormObjHanjaBusu 의 셋 Protocol."""

    ResultString: str


@dataclass
class FormObjHanjaBusu(ParameterAction):
    """양식 개체 한자 부수 변환 결과를 설정한다."""

    action_id: ClassVar[str] = "FormObjHanjaBusu"
    set_name: ClassVar[str] = "HFormObjHanjaBusu"
    result_string: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFormObjHanjaBusuSet", pset)
        if self.result_string is not None:
            s.ResultString = self.result_string


class HFormObjHanjaMeanSet(HasHSet, Protocol):
    """HParameterSet.HFormObjHanjaMean 의 셋 Protocol."""

    ResultString: str


@dataclass
class FormObjHanjaMean(ParameterAction):
    """양식 개체 한자 뜻풀이 변환 결과를 설정한다."""

    action_id: ClassVar[str] = "FormObjHanjaMean"
    set_name: ClassVar[str] = "HFormObjHanjaMean"
    result_string: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFormObjHanjaMeanSet", pset)
        if self.result_string is not None:
            s.ResultString = self.result_string


class HFormObjInputCodeTableSet(HasHSet, Protocol):
    """HParameterSet.HFormObjInputCodeTable 의 셋 Protocol."""

    DefaultCode: int
    ResultString: str


@dataclass
class FormObjInputCodeTable(ParameterAction):
    """양식 개체 문자표(코드) 입력 결과를 설정한다."""

    action_id: ClassVar[str] = "FormObjInputCodeTable"
    set_name: ClassVar[str] = "HFormObjInputCodeTable"
    default_code: int | None = None
    result_string: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFormObjInputCodeTableSet", pset)
        if self.default_code is not None:
            s.DefaultCode = self.default_code
        if self.result_string is not None:
            s.ResultString = self.result_string


class HFormObjInputHanjaSet(HasHSet, Protocol):
    """HParameterSet.HFormObjInputHanja 의 셋 Protocol."""

    InputString: str
    OneChar: int
    ResultLength: int
    ResultString: str


@dataclass
class FormObjInputHanja(ParameterAction):
    """양식 개체 한자 입력 결과를 설정한다."""

    action_id: ClassVar[str] = "FormObjInputHanja"
    set_name: ClassVar[str] = "HFormObjInputHanja"
    input_string: str | None = None
    one_char: int | None = None
    result_length: int | None = None
    result_string: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFormObjInputHanjaSet", pset)
        if self.input_string is not None:
            s.InputString = self.input_string
        if self.one_char is not None:
            s.OneChar = self.one_char
        if self.result_length is not None:
            s.ResultLength = self.result_length
        if self.result_string is not None:
            s.ResultString = self.result_string


class HFormObjInputIdiomSet(HasHSet, Protocol):
    """HParameterSet.HFormObjInputIdiom 의 셋 Protocol."""

    ResultLength: str
    ResultString: str
    SearchString: str


@dataclass
class FormObjInputIdiom(ParameterAction):
    """양식 개체 고사성어 입력 결과를 설정한다."""

    action_id: ClassVar[str] = "FormObjInputIdiom"
    set_name: ClassVar[str] = "HFormObjInputIdiom"
    result_length: str | None = None
    result_string: str | None = None
    search_string: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFormObjInputIdiomSet", pset)
        if self.result_length is not None:
            s.ResultLength = self.result_length
        if self.result_string is not None:
            s.ResultString = self.result_string
        if self.search_string is not None:
            s.SearchString = self.search_string
