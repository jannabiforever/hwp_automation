"""참고문헌 액션."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar, Protocol, cast

from .._com import HasHSet
from .base import ParameterAction


class HBibliographySet(HasHSet, Protocol):
    """HParameterSet.HBibliography 의 셋 Protocol."""

    BibCite: str
    BibGUID: str
    BibHasDocument: str
    BibIndex: int
    BibNameABBREVIATEDCASENUMBER: str
    BibNameACCESSDAY: str
    BibNameACCESSMONTH: str
    BibNameACCESSYEAR: str
    BibNameALBUMTITLE: str
    BibNameBOOKTITLE: str
    BibNameBROADCASTER: str
    BibNameBROADCASTTITLE: str
    BibNameCASENUMBER: str
    BibNameCHAPTERNUMBER: str
    BibNameCITY: str
    BibNameCOMMENTS: str
    BibNameCONFERENCENAME: str
    BibNameCOURT: str
    BibNameDAY: str
    BibNameDEPARTMENT: str
    BibNameDISTRIBUTOR: str
    BibNameDOI: str
    BibNameEDITION: str
    BibNameINSTITUTION: str
    BibNameINTERNETSITETITLE: str
    BibNameISSUE: str
    BibNameJOURNALNAME: str
    BibNameLangType: str
    BibNameMEDIUM: str
    BibNameMONTH: str
    BibNameNUMBERVOLUMES: str
    BibNamePAGE: str
    BibNamePAPER: str
    BibNamePATENTNUMBER: str
    BibNamePATENTTYPE: str
    BibNamePERIODICALTITLE: str
    BibNamePRODUCTION: str
    BibNamePUBLICATIONTITLE: str
    BibNamePUBLISHER: str
    BibNameRECORDINGNUMBER: str
    BibNameREGION: str
    BibNameREPORTER: str
    BibNameSHORTTITLE: str
    BibNameSTANDARDNUMBER: str
    BibNameSTATEPROVINCE: str
    BibNameSTATION: str
    BibNameTAG: str
    BibNameTHEATER: str
    BibNameTHESISTYPE: str
    BibNameTITLE: str
    BibNameURL: str
    BibNameVERSION: str
    BibNameVOLUME: str
    BibNameYEAR: str
    BibStyleIndex: int
    BibType: int


@dataclass
class Bibliography(ParameterAction):
    """참고문헌 항목을 삽입한다."""

    # TODO: 미검증 — 공식 문서에 없음, CreateAction 프로브 필요
    action_id: ClassVar[str] = "Bibliography"
    set_name: ClassVar[str] = "HBibliography"
    bib_cite: str | None = None
    bib_guid: str | None = None
    bib_has_document: str | None = None
    bib_index: int | None = None
    bib_name_abbreviatedcasenumber: str | None = None
    bib_name_accessday: str | None = None
    bib_name_accessmonth: str | None = None
    bib_name_accessyear: str | None = None
    bib_name_albumtitle: str | None = None
    bib_name_booktitle: str | None = None
    bib_name_broadcaster: str | None = None
    bib_name_broadcasttitle: str | None = None
    bib_name_casenumber: str | None = None
    bib_name_chapternumber: str | None = None
    bib_name_city: str | None = None
    bib_name_comments: str | None = None
    bib_name_conferencename: str | None = None
    bib_name_court: str | None = None
    bib_name_day: str | None = None
    bib_name_department: str | None = None
    bib_name_distributor: str | None = None
    bib_name_doi: str | None = None
    bib_name_edition: str | None = None
    bib_name_institution: str | None = None
    bib_name_internetsitetitle: str | None = None
    bib_name_issue: str | None = None
    bib_name_journalname: str | None = None
    bib_name_lang_type: str | None = None
    bib_name_medium: str | None = None
    bib_name_month: str | None = None
    bib_name_numbervolumes: str | None = None
    bib_name_page: str | None = None
    bib_name_paper: str | None = None
    bib_name_patentnumber: str | None = None
    bib_name_patenttype: str | None = None
    bib_name_periodicaltitle: str | None = None
    bib_name_production: str | None = None
    bib_name_publicationtitle: str | None = None
    bib_name_publisher: str | None = None
    bib_name_recordingnumber: str | None = None
    bib_name_region: str | None = None
    bib_name_reporter: str | None = None
    bib_name_shorttitle: str | None = None
    bib_name_standardnumber: str | None = None
    bib_name_stateprovince: str | None = None
    bib_name_station: str | None = None
    bib_name_tag: str | None = None
    bib_name_theater: str | None = None
    bib_name_thesistype: str | None = None
    bib_name_title: str | None = None
    bib_name_url: str | None = None
    bib_name_version: str | None = None
    bib_name_volume: str | None = None
    bib_name_year: str | None = None
    bib_style_index: int | None = None
    bib_type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HBibliographySet", pset)
        if self.bib_cite is not None:
            s.BibCite = self.bib_cite
        if self.bib_guid is not None:
            s.BibGUID = self.bib_guid
        if self.bib_has_document is not None:
            s.BibHasDocument = self.bib_has_document
        if self.bib_index is not None:
            s.BibIndex = self.bib_index
        if self.bib_name_abbreviatedcasenumber is not None:
            s.BibNameABBREVIATEDCASENUMBER = self.bib_name_abbreviatedcasenumber
        if self.bib_name_accessday is not None:
            s.BibNameACCESSDAY = self.bib_name_accessday
        if self.bib_name_accessmonth is not None:
            s.BibNameACCESSMONTH = self.bib_name_accessmonth
        if self.bib_name_accessyear is not None:
            s.BibNameACCESSYEAR = self.bib_name_accessyear
        if self.bib_name_albumtitle is not None:
            s.BibNameALBUMTITLE = self.bib_name_albumtitle
        if self.bib_name_booktitle is not None:
            s.BibNameBOOKTITLE = self.bib_name_booktitle
        if self.bib_name_broadcaster is not None:
            s.BibNameBROADCASTER = self.bib_name_broadcaster
        if self.bib_name_broadcasttitle is not None:
            s.BibNameBROADCASTTITLE = self.bib_name_broadcasttitle
        if self.bib_name_casenumber is not None:
            s.BibNameCASENUMBER = self.bib_name_casenumber
        if self.bib_name_chapternumber is not None:
            s.BibNameCHAPTERNUMBER = self.bib_name_chapternumber
        if self.bib_name_city is not None:
            s.BibNameCITY = self.bib_name_city
        if self.bib_name_comments is not None:
            s.BibNameCOMMENTS = self.bib_name_comments
        if self.bib_name_conferencename is not None:
            s.BibNameCONFERENCENAME = self.bib_name_conferencename
        if self.bib_name_court is not None:
            s.BibNameCOURT = self.bib_name_court
        if self.bib_name_day is not None:
            s.BibNameDAY = self.bib_name_day
        if self.bib_name_department is not None:
            s.BibNameDEPARTMENT = self.bib_name_department
        if self.bib_name_distributor is not None:
            s.BibNameDISTRIBUTOR = self.bib_name_distributor
        if self.bib_name_doi is not None:
            s.BibNameDOI = self.bib_name_doi
        if self.bib_name_edition is not None:
            s.BibNameEDITION = self.bib_name_edition
        if self.bib_name_institution is not None:
            s.BibNameINSTITUTION = self.bib_name_institution
        if self.bib_name_internetsitetitle is not None:
            s.BibNameINTERNETSITETITLE = self.bib_name_internetsitetitle
        if self.bib_name_issue is not None:
            s.BibNameISSUE = self.bib_name_issue
        if self.bib_name_journalname is not None:
            s.BibNameJOURNALNAME = self.bib_name_journalname
        if self.bib_name_lang_type is not None:
            s.BibNameLangType = self.bib_name_lang_type
        if self.bib_name_medium is not None:
            s.BibNameMEDIUM = self.bib_name_medium
        if self.bib_name_month is not None:
            s.BibNameMONTH = self.bib_name_month
        if self.bib_name_numbervolumes is not None:
            s.BibNameNUMBERVOLUMES = self.bib_name_numbervolumes
        if self.bib_name_page is not None:
            s.BibNamePAGE = self.bib_name_page
        if self.bib_name_paper is not None:
            s.BibNamePAPER = self.bib_name_paper
        if self.bib_name_patentnumber is not None:
            s.BibNamePATENTNUMBER = self.bib_name_patentnumber
        if self.bib_name_patenttype is not None:
            s.BibNamePATENTTYPE = self.bib_name_patenttype
        if self.bib_name_periodicaltitle is not None:
            s.BibNamePERIODICALTITLE = self.bib_name_periodicaltitle
        if self.bib_name_production is not None:
            s.BibNamePRODUCTION = self.bib_name_production
        if self.bib_name_publicationtitle is not None:
            s.BibNamePUBLICATIONTITLE = self.bib_name_publicationtitle
        if self.bib_name_publisher is not None:
            s.BibNamePUBLISHER = self.bib_name_publisher
        if self.bib_name_recordingnumber is not None:
            s.BibNameRECORDINGNUMBER = self.bib_name_recordingnumber
        if self.bib_name_region is not None:
            s.BibNameREGION = self.bib_name_region
        if self.bib_name_reporter is not None:
            s.BibNameREPORTER = self.bib_name_reporter
        if self.bib_name_shorttitle is not None:
            s.BibNameSHORTTITLE = self.bib_name_shorttitle
        if self.bib_name_standardnumber is not None:
            s.BibNameSTANDARDNUMBER = self.bib_name_standardnumber
        if self.bib_name_stateprovince is not None:
            s.BibNameSTATEPROVINCE = self.bib_name_stateprovince
        if self.bib_name_station is not None:
            s.BibNameSTATION = self.bib_name_station
        if self.bib_name_tag is not None:
            s.BibNameTAG = self.bib_name_tag
        if self.bib_name_theater is not None:
            s.BibNameTHEATER = self.bib_name_theater
        if self.bib_name_thesistype is not None:
            s.BibNameTHESISTYPE = self.bib_name_thesistype
        if self.bib_name_title is not None:
            s.BibNameTITLE = self.bib_name_title
        if self.bib_name_url is not None:
            s.BibNameURL = self.bib_name_url
        if self.bib_name_version is not None:
            s.BibNameVERSION = self.bib_name_version
        if self.bib_name_volume is not None:
            s.BibNameVOLUME = self.bib_name_volume
        if self.bib_name_year is not None:
            s.BibNameYEAR = self.bib_name_year
        if self.bib_style_index is not None:
            s.BibStyleIndex = self.bib_style_index
        if self.bib_type is not None:
            s.BibType = self.bib_type


class HBibliographyAllSet(HasHSet, Protocol):
    """HParameterSet.HBibliographyAll 의 셋 Protocol (설정 필드 없음)."""


@dataclass
class BibliographyAll(ParameterAction):
    """문서의 모든 참고문헌을 갱신한다."""

    # TODO: 미검증 — 공식 문서에 없음, CreateAction 프로브 필요
    action_id: ClassVar[str] = "BibliographyAll"
    set_name: ClassVar[str] = "HBibliographyAll"

    def fill(self, pset: object) -> None: ...


class HBibliographyNameSet(HasHSet, Protocol):
    """HParameterSet.HBibliographyName 의 셋 Protocol."""

    BibNameCorperate: int
    BibNameFirst: str
    BibNameLast: str
    BibNameMiddle: str
    BibNameType: str


@dataclass
class BibliographyName(ParameterAction):
    """참고문헌 항목의 저자/이름 정보를 설정한다."""

    # TODO: 미검증 — 공식 문서에 없음, CreateAction 프로브 필요
    action_id: ClassVar[str] = "BibliographyName"
    set_name: ClassVar[str] = "HBibliographyName"
    bib_name_corperate: int | None = None
    bib_name_first: str | None = None
    bib_name_last: str | None = None
    bib_name_middle: str | None = None
    bib_name_type: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HBibliographyNameSet", pset)
        if self.bib_name_corperate is not None:
            s.BibNameCorperate = self.bib_name_corperate
        if self.bib_name_first is not None:
            s.BibNameFirst = self.bib_name_first
        if self.bib_name_last is not None:
            s.BibNameLast = self.bib_name_last
        if self.bib_name_middle is not None:
            s.BibNameMiddle = self.bib_name_middle
        if self.bib_name_type is not None:
            s.BibNameType = self.bib_name_type
