"""텍스트 입력 액션."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar, Protocol, cast

from .._com import HasHSet
from .base import ParameterAction


class HInsertTextSet(HasHSet, Protocol):
    """HParameterSet.HInsertText 의 셋 Protocol."""

    Text: str


@dataclass
class InsertText(ParameterAction):
    """커서 위치에 텍스트를 삽입한다."""

    action_id: ClassVar[str] = "InsertText"
    set_name: ClassVar[str] = "HInsertText"
    text: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HInsertTextSet", pset)
        if self.text is not None:
            s.Text = self.text
