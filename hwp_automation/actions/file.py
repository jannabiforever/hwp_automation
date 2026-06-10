"""파일 입출력 액션."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar, Protocol, cast

from .._com import HasHSet
from .base import ParameterAction


class HFileConvertSet(HasHSet, Protocol):
    """HParameterSet.HFileConvert 의 셋 Protocol."""

    Format: str


@dataclass
class FileConvert(ParameterAction):
    """파일을 지정한 형식으로 변환한다."""

    action_id: ClassVar[str] = "FileConvert"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HFileConvert"
    format: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFileConvertSet", pset)
        if self.format is not None:
            s.Format = self.format


class HFileInfoSet(HasHSet, Protocol):
    """HParameterSet.HFileInfo 의 셋 Protocol."""

    Compressed: int
    Encrypted: int
    Format: str
    VersionNum: int
    VersionStr: str


@dataclass
class FileInfo(ParameterAction):
    """파일의 정보(압축·암호화·형식·버전)를 조회한다."""

    action_id: ClassVar[str] = "FileInfo"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HFileInfo"
    compressed: int | None = None
    encrypted: int | None = None
    format: str | None = None
    version_num: int | None = None
    version_str: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFileInfoSet", pset)
        if self.compressed is not None:
            s.Compressed = self.compressed
        if self.encrypted is not None:
            s.Encrypted = self.encrypted
        if self.format is not None:
            s.Format = self.format
        if self.version_num is not None:
            s.VersionNum = self.version_num
        if self.version_str is not None:
            s.VersionStr = self.version_str


class HFileOpenSet(HasHSet, Protocol):
    """HParameterSet.HFileOpen 의 셋 Protocol."""

    Argument: str
    ModifiedFlag: int
    OpenFileName: str
    OpenFlag: int
    OpenFormat: str
    OpenReadOnly: int
    SaveCMFDoc30: int
    SaveDRMDoc: int
    SaveDistribute: int
    SaveFileName: str
    SaveFormat: str
    SaveHwp97: int
    SaveOverWrite: int


@dataclass
class FileOpen(ParameterAction):
    """파일을 연다."""

    action_id: ClassVar[str] = "FileOpen"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HFileOpen"
    argument: str | None = None
    modified_flag: int | None = None
    open_file_name: str | None = None
    open_flag: int | None = None
    open_format: str | None = None
    open_read_only: int | None = None
    save_cmf_doc30: int | None = None
    save_drm_doc: int | None = None
    save_distribute: int | None = None
    save_file_name: str | None = None
    save_format: str | None = None
    save_hwp97: int | None = None
    save_over_write: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFileOpenSet", pset)
        if self.argument is not None:
            s.Argument = self.argument
        if self.modified_flag is not None:
            s.ModifiedFlag = self.modified_flag
        if self.open_file_name is not None:
            s.OpenFileName = self.open_file_name
        if self.open_flag is not None:
            s.OpenFlag = self.open_flag
        if self.open_format is not None:
            s.OpenFormat = self.open_format
        if self.open_read_only is not None:
            s.OpenReadOnly = self.open_read_only
        if self.save_cmf_doc30 is not None:
            s.SaveCMFDoc30 = self.save_cmf_doc30
        if self.save_drm_doc is not None:
            s.SaveDRMDoc = self.save_drm_doc
        if self.save_distribute is not None:
            s.SaveDistribute = self.save_distribute
        if self.save_file_name is not None:
            s.SaveFileName = self.save_file_name
        if self.save_format is not None:
            s.SaveFormat = self.save_format
        if self.save_hwp97 is not None:
            s.SaveHwp97 = self.save_hwp97
        if self.save_over_write is not None:
            s.SaveOverWrite = self.save_over_write


class HFileOpenSaveSet(HasHSet, Protocol):
    """HParameterSet.HFileOpenSave 의 셋 Protocol."""

    Argument: str
    Attributes: int
    Format: str
    Netffice: int
    OpenFlag: int
    OpenReadOnly: int
    filename: str


@dataclass
class FileOpenSave(ParameterAction):
    """파일 열기/저장 공통 옵션을 설정한다."""

    action_id: ClassVar[str] = "FileOpenSave"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HFileOpenSave"
    argument: str | None = None
    attributes: int | None = None
    format: str | None = None
    netffice: int | None = None
    open_flag: int | None = None
    open_read_only: int | None = None
    filename: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFileOpenSaveSet", pset)
        if self.argument is not None:
            s.Argument = self.argument
        if self.attributes is not None:
            s.Attributes = self.attributes
        if self.format is not None:
            s.Format = self.format
        if self.netffice is not None:
            s.Netffice = self.netffice
        if self.open_flag is not None:
            s.OpenFlag = self.open_flag
        if self.open_read_only is not None:
            s.OpenReadOnly = self.open_read_only
        if self.filename is not None:
            s.filename = self.filename


class HFileSaveAsSet(HasHSet, Protocol):
    """HParameterSet.HFileSaveAs 의 셋 Protocol."""

    Argument: str
    ModifiedFlag: int
    OpenFileName: str
    OpenFlag: int
    OpenFormat: str
    OpenReadOnly: int
    SaveCMFDoc30: int
    SaveDRMDoc: int
    SaveDistribute: int
    SaveFileName: str
    SaveFormat: str
    SaveHwp97: int
    SaveOverWrite: int


@dataclass
class FileSaveAs(ParameterAction):
    """현재 문서를 다른 이름으로 저장한다."""

    action_id: ClassVar[str] = "FileSaveAs"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HFileSaveAs"
    argument: str | None = None
    modified_flag: int | None = None
    open_file_name: str | None = None
    open_flag: int | None = None
    open_format: str | None = None
    open_read_only: int | None = None
    save_cmf_doc30: int | None = None
    save_drm_doc: int | None = None
    save_distribute: int | None = None
    save_file_name: str | None = None
    save_format: str | None = None
    save_hwp97: int | None = None
    save_over_write: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFileSaveAsSet", pset)
        if self.argument is not None:
            s.Argument = self.argument
        if self.modified_flag is not None:
            s.ModifiedFlag = self.modified_flag
        if self.open_file_name is not None:
            s.OpenFileName = self.open_file_name
        if self.open_flag is not None:
            s.OpenFlag = self.open_flag
        if self.open_format is not None:
            s.OpenFormat = self.open_format
        if self.open_read_only is not None:
            s.OpenReadOnly = self.open_read_only
        if self.save_cmf_doc30 is not None:
            s.SaveCMFDoc30 = self.save_cmf_doc30
        if self.save_drm_doc is not None:
            s.SaveDRMDoc = self.save_drm_doc
        if self.save_distribute is not None:
            s.SaveDistribute = self.save_distribute
        if self.save_file_name is not None:
            s.SaveFileName = self.save_file_name
        if self.save_format is not None:
            s.SaveFormat = self.save_format
        if self.save_hwp97 is not None:
            s.SaveHwp97 = self.save_hwp97
        if self.save_over_write is not None:
            s.SaveOverWrite = self.save_over_write


class HFileSaveBlockSet(HasHSet, Protocol):
    """HParameterSet.HFileSaveBlock 의 셋 Protocol."""

    Argument: str
    Format: str
    filename: str


@dataclass
class FileSaveBlock(ParameterAction):
    """선택한 블록을 파일로 저장한다."""

    action_id: ClassVar[str] = "FileSaveBlock"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HFileSaveBlock"
    argument: str | None = None
    format: str | None = None
    filename: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFileSaveBlockSet", pset)
        if self.argument is not None:
            s.Argument = self.argument
        if self.format is not None:
            s.Format = self.format
        if self.filename is not None:
            s.filename = self.filename


class HFileSaveDaisySet(HasHSet, Protocol):
    """HParameterSet.HFileSaveDaisy 의 셋 Protocol."""

    Author: str
    FolderName: str
    Title: str
    Uid: str
    filename: str


@dataclass
class FileSaveDaisy(ParameterAction):
    """문서를 데이지(DAISY) 형식으로 저장한다."""

    action_id: ClassVar[str] = "FileSaveDaisy"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HFileSaveDaisy"
    author: str | None = None
    folder_name: str | None = None
    title: str | None = None
    uid: str | None = None
    filename: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFileSaveDaisySet", pset)
        if self.author is not None:
            s.Author = self.author
        if self.folder_name is not None:
            s.FolderName = self.folder_name
        if self.title is not None:
            s.Title = self.title
        if self.uid is not None:
            s.Uid = self.uid
        if self.filename is not None:
            s.filename = self.filename


class HFileSecuritySet(HasHSet, Protocol):
    """HParameterSet.HFileSecurity 의 셋 Protocol."""

    DRMDLLVersion: str
    DocFlag: int
    NoCopy: int
    NoPrint: int
    Notify: int
    PasswordAsk: int
    PasswordFullRange: int
    PasswordString: str
    filename: str


@dataclass
class FileSecurity(ParameterAction):
    """문서 보안(DRM·복사/인쇄 제한·암호)을 설정한다."""

    action_id: ClassVar[str] = "FileSecurity"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HFileSecurity"
    drmdll_version: str | None = None
    doc_flag: int | None = None
    no_copy: int | None = None
    no_print: int | None = None
    notify: int | None = None
    password_ask: int | None = None
    password_full_range: int | None = None
    password_string: str | None = None
    filename: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFileSecuritySet", pset)
        if self.drmdll_version is not None:
            s.DRMDLLVersion = self.drmdll_version
        if self.doc_flag is not None:
            s.DocFlag = self.doc_flag
        if self.no_copy is not None:
            s.NoCopy = self.no_copy
        if self.no_print is not None:
            s.NoPrint = self.no_print
        if self.notify is not None:
            s.Notify = self.notify
        if self.password_ask is not None:
            s.PasswordAsk = self.password_ask
        if self.password_full_range is not None:
            s.PasswordFullRange = self.password_full_range
        if self.password_string is not None:
            s.PasswordString = self.password_string
        if self.filename is not None:
            s.filename = self.filename


class HFileSendMailSet(HasHSet, Protocol):
    """HParameterSet.HFileSendMail 의 셋 Protocol."""

    Filepath: str
    Subject: str
    To: str
    type: int


@dataclass
class FileSendMail(ParameterAction):
    """현재 문서를 첨부해 메일로 보낸다."""

    action_id: ClassVar[str] = "FileSendMail"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HFileSendMail"
    filepath: str | None = None
    subject: str | None = None
    to: str | None = None
    type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFileSendMailSet", pset)
        if self.filepath is not None:
            s.Filepath = self.filepath
        if self.subject is not None:
            s.Subject = self.subject
        if self.to is not None:
            s.To = self.to
        if self.type is not None:
            s.type = self.type


class HFileSetSecuritySet(HasHSet, Protocol):
    """HParameterSet.HFileSetSecurity 의 셋 Protocol."""

    NoCopy: int
    NoPrint: int
    Password: str


@dataclass
class FileSetSecurity(ParameterAction):
    """문서에 복사/인쇄 제한과 암호를 적용한다."""

    action_id: ClassVar[str] = "FileSetSecurity"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HFileSetSecurity"
    no_copy: int | None = None
    no_print: int | None = None
    password: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFileSetSecuritySet", pset)
        if self.no_copy is not None:
            s.NoCopy = self.no_copy
        if self.no_print is not None:
            s.NoPrint = self.no_print
        if self.password is not None:
            s.Password = self.password


class HFileXMLSchemaSet(HasHSet, Protocol):
    """HParameterSet.HFileXMLSchema 의 셋 Protocol."""

    NodeCreationOption: int


@dataclass
class FileXMLSchema(ParameterAction):
    """XML 스키마 노드 생성 옵션을 설정한다."""

    action_id: ClassVar[str] = "FileXMLSchema"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HFileXMLSchema"
    node_creation_option: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFileXMLSchemaSet", pset)
        if self.node_creation_option is not None:
            s.NodeCreationOption = self.node_creation_option
