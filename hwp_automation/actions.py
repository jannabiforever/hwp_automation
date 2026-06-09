"""파라미터셋 액션 빌더.

HWP의 '액션 + 파라미터셋' 관용구(GetDefault → 필드 설정 → Execute)에서
액션 ID·파라미터셋·필드를 단일 타입 객체로 봉인한다. 세 문자열 네임스페이스가
서로 어긋날 수 없고, 필드 접근이 정적으로 타입 검사된다.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import TYPE_CHECKING, ClassVar

from ._com import HInsertTextSet

if TYPE_CHECKING:
    from ._com import HasHSet, ParameterSets


class ParameterAction[TSet: HasHSet](ABC):
    """액션 ID와 파라미터셋을 묶는 빌더 베이스."""

    action_id: ClassVar[str]

    @abstractmethod
    def select(self, registry: ParameterSets) -> TSet:
        """레지스트리에서 이 액션의 파라미터셋을 꺼낸다 (정적 타입 접근)."""

    @abstractmethod
    def fill(self, pset: TSet) -> None:
        """GetDefault 이후, 셋의 필드를 이 빌더의 값으로 채운다."""


@dataclass
class InsertText(ParameterAction[HInsertTextSet]):
    """커서 위치에 텍스트를 삽입한다."""

    action_id: ClassVar[str] = "InsertText"
    text: str = ""

    def select(self, registry: ParameterSets) -> HInsertTextSet:
        return registry.HInsertText

    def fill(self, pset: HInsertTextSet) -> None:
        pset.Text = self.text
