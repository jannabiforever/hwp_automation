"""기타 액션 입력 빌더 (AI 명령, CCL, 전자우편, 보안, XML 등)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar, Protocol, cast

from .._com import HasHSet
from .base import ParameterAction


class HAICommandSet(HasHSet, Protocol):
    """HParameterSet.HAICommand 의 셋 Protocol."""

    CommandID: int
    CommandValue: int
    CommandValueStr: str
    ExtractionOption: int
    ExtractionOutputPath: str
    ExtractionPath: str
    ResultPath: int


@dataclass
class AICommand(ParameterAction):
    """AI 명령을 실행한다."""

    action_id: ClassVar[str] = "AICommand"
    set_name: ClassVar[str] = "HAICommand"
    command_id: int | None = None
    command_value: int | None = None
    command_value_str: str | None = None
    extraction_option: int | None = None
    extraction_output_path: str | None = None
    extraction_path: str | None = None
    result_path: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HAICommandSet", pset)
        if self.command_id is not None:
            s.CommandID = self.command_id
        if self.command_value is not None:
            s.CommandValue = self.command_value
        if self.command_value_str is not None:
            s.CommandValueStr = self.command_value_str
        if self.extraction_option is not None:
            s.ExtractionOption = self.extraction_option
        if self.extraction_output_path is not None:
            s.ExtractionOutputPath = self.extraction_output_path
        if self.extraction_path is not None:
            s.ExtractionPath = self.extraction_path
        if self.result_path is not None:
            s.ResultPath = self.result_path


class HCCLMarkSet(HasHSet, Protocol):
    """HParameterSet.HCCLMark 의 셋 Protocol."""

    ImageSize: int
    LicenseCountry: int
    PermitCommercial: int
    PermitModify: int
    ShowImageText: int


@dataclass
class CCLMark(ParameterAction):
    """CCL(저작물 이용 허락) 마크를 삽입한다."""

    # TODO: 미검증 — 공식 문서에 없음, CreateAction 프로브 필요
    action_id: ClassVar[str] = "CCLMark"
    set_name: ClassVar[str] = "HCCLMark"
    image_size: int | None = None
    license_country: int | None = None
    permit_commercial: int | None = None
    permit_modify: int | None = None
    show_image_text: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HCCLMarkSet", pset)
        if self.image_size is not None:
            s.ImageSize = self.image_size
        if self.license_country is not None:
            s.LicenseCountry = self.license_country
        if self.permit_commercial is not None:
            s.PermitCommercial = self.permit_commercial
        if self.permit_modify is not None:
            s.PermitModify = self.permit_modify
        if self.show_image_text is not None:
            s.ShowImageText = self.show_image_text


class HEPostSet(HasHSet, Protocol):
    """HParameterSet.HEPost 의 셋 Protocol."""

    BackImage: str
    Desc1: str
    Desc2: str
    Desc3: str
    Email: str
    EpostGuide: str
    EpostUrl: str
    EpostXML: str
    FrontImage: str
    MaxPage: int
    PagePerPrice: int
    Title: str
    isOnline: int


@dataclass
class EPost(ParameterAction):
    """전자우편(e-Post) 발송 정보를 설정한다."""

    # TODO: 미검증 — 공식 문서에 없음, CreateAction 프로브 필요
    action_id: ClassVar[str] = "EPost"
    set_name: ClassVar[str] = "HEPost"
    back_image: str | None = None
    desc1: str | None = None
    desc2: str | None = None
    desc3: str | None = None
    email: str | None = None
    epost_guide: str | None = None
    epost_url: str | None = None
    epost_xml: str | None = None
    front_image: str | None = None
    max_page: int | None = None
    page_per_price: int | None = None
    title: str | None = None
    is_online: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HEPostSet", pset)
        if self.back_image is not None:
            s.BackImage = self.back_image
        if self.desc1 is not None:
            s.Desc1 = self.desc1
        if self.desc2 is not None:
            s.Desc2 = self.desc2
        if self.desc3 is not None:
            s.Desc3 = self.desc3
        if self.email is not None:
            s.Email = self.email
        if self.epost_guide is not None:
            s.EpostGuide = self.epost_guide
        if self.epost_url is not None:
            s.EpostUrl = self.epost_url
        if self.epost_xml is not None:
            s.EpostXML = self.epost_xml
        if self.front_image is not None:
            s.FrontImage = self.front_image
        if self.max_page is not None:
            s.MaxPage = self.max_page
        if self.page_per_price is not None:
            s.PagePerPrice = self.page_per_price
        if self.title is not None:
            s.Title = self.title
        if self.is_online is not None:
            s.isOnline = self.is_online


class HQCorrectSet(HasHSet, Protocol):
    """HParameterSet.HQCorrect 의 셋 Protocol."""

    HyperLinkRunKey: int
    LauncherKey: int


@dataclass
class QCorrect(ParameterAction):
    """빠른 교정(Quick Correct)을 실행한다.

    동일 셋을 쓰는 다른 액션: QuickCorrect Run, QuickCorrect Edit,
    QuickCorrect Sound, QuickCommand Run
    """

    action_id: ClassVar[str] = "QuickCorrect"  # 공식 문서 확인 (ActionObject.pdf)
    set_name: ClassVar[str] = "HQCorrect"
    hyper_link_run_key: int | None = None
    launcher_key: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HQCorrectSet", pset)
        if self.hyper_link_run_key is not None:
            s.HyperLinkRunKey = self.hyper_link_run_key
        if self.launcher_key is not None:
            s.LauncherKey = self.launcher_key


class HRWPasswordSet(HasHSet, Protocol):
    """HParameterSet.HRWPassword 의 셋 Protocol."""

    Ask: int
    FullRange: int
    ReadOnly: int
    ReadString: str
    WriteString: str


@dataclass
class RWPassword(ParameterAction):
    """읽기/쓰기 암호를 설정한다."""

    # TODO: 미검증 — 공식 문서에 없음, CreateAction 프로브 필요
    action_id: ClassVar[str] = "RWPassword"
    set_name: ClassVar[str] = "HRWPassword"
    ask: int | None = None
    full_range: int | None = None
    read_only: int | None = None
    read_string: str | None = None
    write_string: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HRWPasswordSet", pset)
        if self.ask is not None:
            s.Ask = self.ask
        if self.full_range is not None:
            s.FullRange = self.full_range
        if self.read_only is not None:
            s.ReadOnly = self.read_only
        if self.read_string is not None:
            s.ReadString = self.read_string
        if self.write_string is not None:
            s.WriteString = self.write_string


class HXMLOpenSaveSet(HasHSet, Protocol):
    """HParameterSet.HXMLOpenSave 의 셋 Protocol."""

    Argument: str
    OpenFlag: int
    XmlFileName: str
    XslFileName: str


@dataclass
class XMLOpenSave(ParameterAction):
    """XML 문서를 열거나 저장한다.

    동일 셋을 쓰는 다른 액션: ASaveXMLDoc
    """

    action_id: ClassVar[str] = "AOpenXMLDoc"  # 공식 문서 확인 (ActionObject.pdf)
    set_name: ClassVar[str] = "HXMLOpenSave"
    argument: str | None = None
    open_flag: int | None = None
    xml_file_name: str | None = None
    xsl_file_name: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HXMLOpenSaveSet", pset)
        if self.argument is not None:
            s.Argument = self.argument
        if self.open_flag is not None:
            s.OpenFlag = self.open_flag
        if self.xml_file_name is not None:
            s.XmlFileName = self.xml_file_name
        if self.xsl_file_name is not None:
            s.XslFileName = self.xsl_file_name


class HXMLSchemaSet(HasHSet, Protocol):
    """HParameterSet.HXMLSchema 의 셋 Protocol."""

    HwpFileName: str
    SchemaFileName: str
    TemplateFileName: str
    TemplateName: str


@dataclass
class XMLSchema(ParameterAction):
    """XML 스키마/템플릿을 설정한다."""

    action_id: ClassVar[str] = "ACreateSchema"  # 공식 문서 확인 (ActionObject.pdf)
    set_name: ClassVar[str] = "HXMLSchema"
    hwp_file_name: str | None = None
    schema_file_name: str | None = None
    template_file_name: str | None = None
    template_name: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HXMLSchemaSet", pset)
        if self.hwp_file_name is not None:
            s.HwpFileName = self.hwp_file_name
        if self.schema_file_name is not None:
            s.SchemaFileName = self.schema_file_name
        if self.template_file_name is not None:
            s.TemplateFileName = self.template_file_name
        if self.template_name is not None:
            s.TemplateName = self.template_name


class HXSecuritySet(HasHSet, Protocol):
    """HParameterSet.HXSecurity 의 셋 Protocol."""

    CanonicalMethod: int
    CertificationInfo: str
    CertificationInfoAll: str
    DataPath: str
    EncryptionMethod: int
    HashMethod: int
    PrivInfo: str
    PrivateKey: str
    PublicKeyInfoLength: int
    SigValidate: int
    SigValidateDlg: int
    SignatureMethod: int
    XsecSigTarget: int
    XsecTargetHwp: int


@dataclass
class XSecurity(ParameterAction):
    """전자 서명/암호화 보안 정보를 설정한다."""

    # TODO: 미검증 — 공식 문서에 없음, CreateAction 프로브 필요
    action_id: ClassVar[str] = "XSecurity"
    set_name: ClassVar[str] = "HXSecurity"
    canonical_method: int | None = None
    certification_info: str | None = None
    certification_info_all: str | None = None
    data_path: str | None = None
    encryption_method: int | None = None
    hash_method: int | None = None
    priv_info: str | None = None
    private_key: str | None = None
    public_key_info_length: int | None = None
    sig_validate: int | None = None
    sig_validate_dlg: int | None = None
    signature_method: int | None = None
    xsec_sig_target: int | None = None
    xsec_target_hwp: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HXSecuritySet", pset)
        if self.canonical_method is not None:
            s.CanonicalMethod = self.canonical_method
        if self.certification_info is not None:
            s.CertificationInfo = self.certification_info
        if self.certification_info_all is not None:
            s.CertificationInfoAll = self.certification_info_all
        if self.data_path is not None:
            s.DataPath = self.data_path
        if self.encryption_method is not None:
            s.EncryptionMethod = self.encryption_method
        if self.hash_method is not None:
            s.HashMethod = self.hash_method
        if self.priv_info is not None:
            s.PrivInfo = self.priv_info
        if self.private_key is not None:
            s.PrivateKey = self.private_key
        if self.public_key_info_length is not None:
            s.PublicKeyInfoLength = self.public_key_info_length
        if self.sig_validate is not None:
            s.SigValidate = self.sig_validate
        if self.sig_validate_dlg is not None:
            s.SigValidateDlg = self.sig_validate_dlg
        if self.signature_method is not None:
            s.SignatureMethod = self.signature_method
        if self.xsec_sig_target is not None:
            s.XsecSigTarget = self.xsec_sig_target
        if self.xsec_target_hwp is not None:
            s.XsecTargetHwp = self.xsec_target_hwp
