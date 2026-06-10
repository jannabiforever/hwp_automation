"""메타데이터/메타태그 액션."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar, Protocol, cast

from .._com import HasHSet
from .base import ParameterAction


class HMetaDataSet(HasHSet, Protocol):
    """HParameterSet.HMetaData 의 셋 Protocol."""

    MetaDataTag: str


@dataclass
class MetaData(ParameterAction):
    """문서 메타데이터를 설정한다.

    TODO: 미검증 — 공식 문서에 없음, CreateAction 프로브 필요
    """

    action_id: ClassVar[str] = "MetaData"
    set_name: ClassVar[str] = "HMetaData"
    meta_data_tag: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HMetaDataSet", pset)
        if self.meta_data_tag is not None:
            s.MetaDataTag = self.meta_data_tag


class HMetaTagSet(HasHSet, Protocol):
    """HParameterSet.HMetaTag 의 셋 Protocol."""

    MetaTagInstID: int
    MetaTagName: str


@dataclass
class MetaTag(ParameterAction):
    """메타태그를 설정한다."""

    action_id: ClassVar[str] = "MetaTag"
    set_name: ClassVar[str] = "HMetaTag"
    meta_tag_inst_id: int | None = None
    meta_tag_name: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HMetaTagSet", pset)
        if self.meta_tag_inst_id is not None:
            s.MetaTagInstID = self.meta_tag_inst_id
        if self.meta_tag_name is not None:
            s.MetaTagName = self.meta_tag_name


class HMetaTagDeleteSet(HasHSet, Protocol):
    """HParameterSet.HMetaTagDelete 의 셋 Protocol."""

    MetaTagInstID: int


@dataclass
class MetaTagDelete(ParameterAction):
    """메타태그를 삭제한다.

    TODO: 미검증 — 공식 문서에 없음, CreateAction 프로브 필요
    """

    action_id: ClassVar[str] = "MetaTagDelete"
    set_name: ClassVar[str] = "HMetaTagDelete"
    meta_tag_inst_id: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HMetaTagDeleteSet", pset)
        if self.meta_tag_inst_id is not None:
            s.MetaTagInstID = self.meta_tag_inst_id
