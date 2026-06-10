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

    action_id: ClassVar[str] = "Style"  # TODO: 런타임 검증 (셋명 기반 추정)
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

    action_id: ClassVar[str] = "StyleDelete"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HStyleDelete"
    alternation: int | None = None
    target: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HStyleDeleteSet", pset)
        if self.alternation is not None:
            s.Alternation = self.alternation
        if self.target is not None:
            s.Target = self.target


class HStyleItemSet(HasHSet, Protocol):
    """HParameterSet.HStyleItem 의 셋 Protocol."""

    LockForm: int
    NameEng: str
    NameLocal: str
    Next: int
    type: int


@dataclass
class StyleItem(ParameterAction):
    """스타일 항목(이름/종류/다음 스타일 등)을 설정한다."""

    action_id: ClassVar[str] = "StyleItem"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HStyleItem"
    lock_form: int | None = None
    name_eng: str | None = None
    name_local: str | None = None
    next: int | None = None
    type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HStyleItemSet", pset)
        if self.lock_form is not None:
            s.LockForm = self.lock_form
        if self.name_eng is not None:
            s.NameEng = self.name_eng
        if self.name_local is not None:
            s.NameLocal = self.name_local
        if self.next is not None:
            s.Next = self.next
        if self.type is not None:
            s.type = self.type


class HStyleTemplateSet(HasHSet, Protocol):
    """HParameterSet.HStyleTemplate 의 셋 Protocol."""

    filename: str


@dataclass
class StyleTemplate(ParameterAction):
    """스타일 템플릿 파일을 적용한다."""

    action_id: ClassVar[str] = "StyleTemplate"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HStyleTemplate"
    filename: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HStyleTemplateSet", pset)
        if self.filename is not None:
            s.filename = self.filename
