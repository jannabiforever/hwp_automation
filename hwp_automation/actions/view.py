"""화면 보기 관련 액션."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar, Protocol, cast

from .._com import HasHSet
from .base import ParameterAction


class HViewColorThemeSet(HasHSet, Protocol):
    """HParameterSet.HViewColorTheme 의 셋 Protocol."""

    ColorTemplate: int
    ViewColorCustomBack: int
    ViewColorCustomDisabled: int
    ViewColorCustomIndex1: int
    ViewColorCustomIndex2: int
    ViewColorCustomText: int


@dataclass
class ViewColorTheme(ParameterAction):
    """화면 표시 색상 테마를 설정한다."""

    action_id: ClassVar[str] = "ViewColorTheme"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HViewColorTheme"
    color_template: int | None = None
    view_color_custom_back: int | None = None
    view_color_custom_disabled: int | None = None
    view_color_custom_index1: int | None = None
    view_color_custom_index2: int | None = None
    view_color_custom_text: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HViewColorThemeSet", pset)
        if self.color_template is not None:
            s.ColorTemplate = self.color_template
        if self.view_color_custom_back is not None:
            s.ViewColorCustomBack = self.view_color_custom_back
        if self.view_color_custom_disabled is not None:
            s.ViewColorCustomDisabled = self.view_color_custom_disabled
        if self.view_color_custom_index1 is not None:
            s.ViewColorCustomIndex1 = self.view_color_custom_index1
        if self.view_color_custom_index2 is not None:
            s.ViewColorCustomIndex2 = self.view_color_custom_index2
        if self.view_color_custom_text is not None:
            s.ViewColorCustomText = self.view_color_custom_text


class HViewPropertiesSet(HasHSet, Protocol):
    """HParameterSet.HViewProperties 의 셋 Protocol."""

    DragDrop: int
    MouseWheelDir: int
    OptionFlag: int
    PageDir: int
    ZoomCntX: int
    ZoomCntY: int
    ZoomCustomDlg: int
    ZoomMirror: int
    ZoomRatio: int
    ZoomType: int


@dataclass
class ViewProperties(ParameterAction):
    """화면 보기 속성(확대/축소·페이지 방향 등)을 설정한다."""

    action_id: ClassVar[str] = "ViewProperties"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HViewProperties"
    drag_drop: int | None = None
    mouse_wheel_dir: int | None = None
    option_flag: int | None = None
    page_dir: int | None = None
    zoom_cnt_x: int | None = None
    zoom_cnt_y: int | None = None
    zoom_custom_dlg: int | None = None
    zoom_mirror: int | None = None
    zoom_ratio: int | None = None
    zoom_type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HViewPropertiesSet", pset)
        if self.drag_drop is not None:
            s.DragDrop = self.drag_drop
        if self.mouse_wheel_dir is not None:
            s.MouseWheelDir = self.mouse_wheel_dir
        if self.option_flag is not None:
            s.OptionFlag = self.option_flag
        if self.page_dir is not None:
            s.PageDir = self.page_dir
        if self.zoom_cnt_x is not None:
            s.ZoomCntX = self.zoom_cnt_x
        if self.zoom_cnt_y is not None:
            s.ZoomCntY = self.zoom_cnt_y
        if self.zoom_custom_dlg is not None:
            s.ZoomCustomDlg = self.zoom_custom_dlg
        if self.zoom_mirror is not None:
            s.ZoomMirror = self.zoom_mirror
        if self.zoom_ratio is not None:
            s.ZoomRatio = self.zoom_ratio
        if self.zoom_type is not None:
            s.ZoomType = self.zoom_type


class HViewStatusSet(HasHSet, Protocol):
    """HParameterSet.HViewStatus 의 셋 Protocol."""

    ViewPosX: int
    ViewPosY: int
    type: int


@dataclass
class ViewStatus(ParameterAction):
    """화면 보기 상태(스크롤 위치 등)를 설정한다."""

    action_id: ClassVar[str] = "ViewStatus"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HViewStatus"
    view_pos_x: int | None = None
    view_pos_y: int | None = None
    type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HViewStatusSet", pset)
        if self.view_pos_x is not None:
            s.ViewPosX = self.view_pos_x
        if self.view_pos_y is not None:
            s.ViewPosY = self.view_pos_y
        if self.type is not None:
            s.type = self.type
