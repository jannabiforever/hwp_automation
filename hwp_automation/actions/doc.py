"""문서 관련 액션."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar, Protocol, cast

from .._com import HasHSet
from .base import ParameterAction


class HDocDRMSet(HasHSet, Protocol):
    """HParameterSet.HDocDRM 의 셋 Protocol."""

    AskCert: int
    Cert: str
    DecryptKey: str
    Flag: int


@dataclass
class DocDRM(ParameterAction):
    """문서 DRM(보안) 설정을 적용한다."""

    # TODO: 미검증 — 공식 문서에 없음, CreateAction 프로브 필요
    action_id: ClassVar[str] = "DocDRM"
    set_name: ClassVar[str] = "HDocDRM"
    ask_cert: int | None = None
    cert: str | None = None
    decrypt_key: str | None = None
    flag: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HDocDRMSet", pset)
        if self.ask_cert is not None:
            s.AskCert = self.ask_cert
        if self.cert is not None:
            s.Cert = self.cert
        if self.decrypt_key is not None:
            s.DecryptKey = self.decrypt_key
        if self.flag is not None:
            s.Flag = self.flag


class HDocDataSet(HasHSet, Protocol):
    """HParameterSet.HDocData 의 셋 Protocol."""

    type: str


@dataclass
class DocData(ParameterAction):
    """문서 데이터 종류를 지정한다."""

    # TODO: 미검증 — 공식 문서에 없음, CreateAction 프로브 필요
    action_id: ClassVar[str] = "DocData"
    set_name: ClassVar[str] = "HDocData"
    type: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HDocDataSet", pset)
        if self.type is not None:
            s.type = self.type


class HDocFiltersSet(HasHSet, Protocol):
    """HParameterSet.HDocFilters 의 셋 Protocol."""

    DocFilters: str
    Hide: str
    type: int


@dataclass
class DocFilters(ParameterAction):
    """문서 입출력 필터를 설정한다."""

    action_id: ClassVar[str] = "GetDocFilters"  # 공식 문서 확인 (ActionObject.pdf)
    set_name: ClassVar[str] = "HDocFilters"
    doc_filters: str | None = None
    hide: str | None = None
    type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HDocFiltersSet", pset)
        if self.doc_filters is not None:
            s.DocFilters = self.doc_filters
        if self.hide is not None:
            s.Hide = self.hide
        if self.type is not None:
            s.type = self.type


class HDocFindInfoSet(HasHSet, Protocol):
    """HParameterSet.HDocFindInfo 의 셋 Protocol."""

    ListID: int
    ParaID: int
    pos: int


@dataclass
class DocFindInfo(ParameterAction):
    """문서 내 위치(찾기) 정보를 지정한다."""

    action_id: ClassVar[str] = "DocFindNext"  # 공식 문서 확인 (ActionObject.pdf)
    set_name: ClassVar[str] = "HDocFindInfo"
    list_id: int | None = None
    para_id: int | None = None
    pos: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HDocFindInfoSet", pset)
        if self.list_id is not None:
            s.ListID = self.list_id
        if self.para_id is not None:
            s.ParaID = self.para_id
        if self.pos is not None:
            s.pos = self.pos
