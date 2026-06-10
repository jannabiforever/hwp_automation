"""스타일 액션."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar, Protocol, cast

from .._com import HasHSet
from .base import ParameterAction


class HStyleSet(HasHSet, Protocol):
    """HParameterSet.HStyle 의 셋 Protocol."""

    Apply: int


@dataclass
class Style(ParameterAction):
    """문단/글자 스타일을 적용한다."""

    action_id: ClassVar[str] = "Style"
    set_name: ClassVar[str] = "HStyle"
    apply: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HStyleSet", pset)
        if self.apply is not None:
            s.Apply = self.apply


class HStyleDeleteSet(HasHSet, Protocol):
    """HParameterSet.HStyleDelete 의 셋 Protocol."""

    Alternation: int
    Target: int


@dataclass
class StyleDelete(ParameterAction):
    """스타일을 삭제한다."""

    action_id: ClassVar[str] = "StyleDelete"
    set_name: ClassVar[str] = "HStyleDelete"
    alternation: int | None = None
    target: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HStyleDeleteSet", pset)
        if self.alternation is not None:
            s.Alternation = self.alternation
        if self.target is not None:
            s.Target = self.target


class HStyleTemplateSet(HasHSet, Protocol):
    """HParameterSet.HStyleTemplate 의 셋 Protocol."""

    filename: str


@dataclass
class StyleTemplate(ParameterAction):
    """스타일 템플릿 파일을 적용한다."""

    action_id: ClassVar[str] = "StyleTemplate"
    set_name: ClassVar[str] = "HStyleTemplate"
    filename: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HStyleTemplateSet", pset)
        if self.filename is not None:
            s.filename = self.filename
