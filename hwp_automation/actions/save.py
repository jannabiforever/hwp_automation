"""저장 관련 액션."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar, Protocol, cast

from .._com import HasHSet
from .base import ParameterAction


class HSaveAsImageSet(HasHSet, Protocol):
    """HParameterSet.HSaveAsImage 의 셋 Protocol."""

    AllFormat: int
    DelCutting: int
    ExtendFormat: int
    MinHeight: int
    MinWidth: int
    ResizeImage: int
    SaveAsFormat: int
    SaveDpiX: int
    SaveDpiY: int
    SaveType: int
    resolution: int


@dataclass
class SaveAsImage(ParameterAction):
    """현재 문서를 이미지로 저장한다."""

    # TODO: 미검증 — 공식 문서에 없음, CreateAction 프로브 필요
    action_id: ClassVar[str] = "SaveAsImage"
    set_name: ClassVar[str] = "HSaveAsImage"
    all_format: int | None = None
    del_cutting: int | None = None
    extend_format: int | None = None
    min_height: int | None = None
    min_width: int | None = None
    resize_image: int | None = None
    save_as_format: int | None = None
    save_dpi_x: int | None = None
    save_dpi_y: int | None = None
    save_type: int | None = None
    resolution: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HSaveAsImageSet", pset)
        if self.all_format is not None:
            s.AllFormat = self.all_format
        if self.del_cutting is not None:
            s.DelCutting = self.del_cutting
        if self.extend_format is not None:
            s.ExtendFormat = self.extend_format
        if self.min_height is not None:
            s.MinHeight = self.min_height
        if self.min_width is not None:
            s.MinWidth = self.min_width
        if self.resize_image is not None:
            s.ResizeImage = self.resize_image
        if self.save_as_format is not None:
            s.SaveAsFormat = self.save_as_format
        if self.save_dpi_x is not None:
            s.SaveDpiX = self.save_dpi_x
        if self.save_dpi_y is not None:
            s.SaveDpiY = self.save_dpi_y
        if self.save_type is not None:
            s.SaveType = self.save_type
        if self.resolution is not None:
            s.resolution = self.resolution


class HSaveFootnoteSet(HasHSet, Protocol):
    """HParameterSet.HSaveFootnote 의 셋 Protocol."""

    Flag: int
    filename: str


@dataclass
class SaveFootnote(ParameterAction):
    """각주/미주 내용을 파일로 저장한다."""

    action_id: ClassVar[str] = "SaveFootnote"
    set_name: ClassVar[str] = "HSaveFootnote"
    flag: int | None = None
    filename: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HSaveFootnoteSet", pset)
        if self.flag is not None:
            s.Flag = self.flag
        if self.filename is not None:
            s.filename = self.filename


class HSaveUserInfoFileSet(HasHSet, Protocol):
    """HParameterSet.HSaveUserInfoFile 의 셋 Protocol."""

    ExistMacroIdiomPath: int
    ExistTemplDocPath: int
    MacroIdiomPath: str
    SaveBaseTemplDoc: int
    TemplDocPath: str
    UserInfoDataFilePath: str


@dataclass
class SaveUserInfoFile(ParameterAction):
    """사용자 정보 파일을 저장한다."""

    # TODO: 미검증 — 공식 문서에 없음, CreateAction 프로브 필요
    action_id: ClassVar[str] = "SaveUserInfoFile"
    set_name: ClassVar[str] = "HSaveUserInfoFile"
    exist_macro_idiom_path: int | None = None
    exist_templ_doc_path: int | None = None
    macro_idiom_path: str | None = None
    save_base_templ_doc: int | None = None
    templ_doc_path: str | None = None
    user_info_data_file_path: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HSaveUserInfoFileSet", pset)
        if self.exist_macro_idiom_path is not None:
            s.ExistMacroIdiomPath = self.exist_macro_idiom_path
        if self.exist_templ_doc_path is not None:
            s.ExistTemplDocPath = self.exist_templ_doc_path
        if self.macro_idiom_path is not None:
            s.MacroIdiomPath = self.macro_idiom_path
        if self.save_base_templ_doc is not None:
            s.SaveBaseTemplDoc = self.save_base_templ_doc
        if self.templ_doc_path is not None:
            s.TemplDocPath = self.templ_doc_path
        if self.user_info_data_file_path is not None:
            s.UserInfoDataFilePath = self.user_info_data_file_path
