"""양식 개체(폼) 액션."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar, Protocol, cast

from .._com import HasHSet
from .base import ParameterAction


class HFormButtonAttrSet(HasHSet, Protocol):
    """HParameterSet.HFormButtonAttr 의 셋 Protocol."""

    BackStyle: int
    Caption: str
    RadioGroupName: str
    TriState: int
    Value: int


@dataclass
class FormButtonAttr(ParameterAction):
    """양식 버튼 개체의 속성을 설정한다."""

    action_id: ClassVar[str] = "FormButtonAttr"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HFormButtonAttr"
    back_style: int | None = None
    caption: str | None = None
    radio_group_name: str | None = None
    tri_state: int | None = None
    value: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFormButtonAttrSet", pset)
        if self.back_style is not None:
            s.BackStyle = self.back_style
        if self.caption is not None:
            s.Caption = self.caption
        if self.radio_group_name is not None:
            s.RadioGroupName = self.radio_group_name
        if self.tri_state is not None:
            s.TriState = self.tri_state
        if self.value is not None:
            s.Value = self.value


class HFormCharshapeattrSet(HasHSet, Protocol):
    """HParameterSet.HFormCharshapeattr 의 셋 Protocol."""

    AutoSize: int
    FollowContext: int
    WordWarp: int


@dataclass
class FormCharshapeattr(ParameterAction):
    """양식 개체의 글자 모양 속성을 설정한다."""

    action_id: ClassVar[str] = "FormCharshapeattr"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HFormCharshapeattr"
    auto_size: int | None = None
    follow_context: int | None = None
    word_warp: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFormCharshapeattrSet", pset)
        if self.auto_size is not None:
            s.AutoSize = self.auto_size
        if self.follow_context is not None:
            s.FollowContext = self.follow_context
        if self.word_warp is not None:
            s.WordWarp = self.word_warp


class HFormComboboxAttrSet(HasHSet, Protocol):
    """HParameterSet.HFormComboboxAttr 의 셋 Protocol."""

    EditEnable: int
    ListBoxRows: int
    ListBoxWidth: int
    Text: str


@dataclass
class FormComboboxAttr(ParameterAction):
    """양식 콤보 상자 개체의 속성을 설정한다."""

    action_id: ClassVar[str] = "FormComboboxAttr"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HFormComboboxAttr"
    edit_enable: int | None = None
    list_box_rows: int | None = None
    list_box_width: int | None = None
    text: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFormComboboxAttrSet", pset)
        if self.edit_enable is not None:
            s.EditEnable = self.edit_enable
        if self.list_box_rows is not None:
            s.ListBoxRows = self.list_box_rows
        if self.list_box_width is not None:
            s.ListBoxWidth = self.list_box_width
        if self.text is not None:
            s.Text = self.text


class HFormCommonAttrSet(HasHSet, Protocol):
    """HParameterSet.HFormCommonAttr 의 셋 Protocol."""

    BackColor: int
    BorderType: int
    Color: int
    Command: str
    DrawFrame: int
    Editable: int
    Enabled: int
    GroupName: str
    Printable: int
    TabOrder: int
    TabStop: int
    name: str


@dataclass
class FormCommonAttr(ParameterAction):
    """양식 개체 공통 속성을 설정한다."""

    action_id: ClassVar[str] = "FormCommonAttr"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HFormCommonAttr"
    back_color: int | None = None
    border_type: int | None = None
    color: int | None = None
    command: str | None = None
    draw_frame: int | None = None
    editable: int | None = None
    enabled: int | None = None
    group_name: str | None = None
    printable: int | None = None
    tab_order: int | None = None
    tab_stop: int | None = None
    name: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFormCommonAttrSet", pset)
        if self.back_color is not None:
            s.BackColor = self.back_color
        if self.border_type is not None:
            s.BorderType = self.border_type
        if self.color is not None:
            s.Color = self.color
        if self.command is not None:
            s.Command = self.command
        if self.draw_frame is not None:
            s.DrawFrame = self.draw_frame
        if self.editable is not None:
            s.Editable = self.editable
        if self.enabled is not None:
            s.Enabled = self.enabled
        if self.group_name is not None:
            s.GroupName = self.group_name
        if self.printable is not None:
            s.Printable = self.printable
        if self.tab_order is not None:
            s.TabOrder = self.tab_order
        if self.tab_stop is not None:
            s.TabStop = self.tab_stop
        if self.name is not None:
            s.name = self.name


class HFormEditAttrSet(HasHSet, Protocol):
    """HParameterSet.HFormEditAttr 의 셋 Protocol."""

    AlignText: int
    MaxLength: int
    MultiLine: int
    Number: int
    PasswordChar: int
    ReadOnly: int
    ScrollBars: int
    TabKeyBehavior: int
    Text: str


@dataclass
class FormEditAttr(ParameterAction):
    """양식 입력 상자(에디트) 개체의 속성을 설정한다."""

    action_id: ClassVar[str] = "FormEditAttr"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HFormEditAttr"
    align_text: int | None = None
    max_length: int | None = None
    multi_line: int | None = None
    number: int | None = None
    password_char: int | None = None
    read_only: int | None = None
    scroll_bars: int | None = None
    tab_key_behavior: int | None = None
    text: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFormEditAttrSet", pset)
        if self.align_text is not None:
            s.AlignText = self.align_text
        if self.max_length is not None:
            s.MaxLength = self.max_length
        if self.multi_line is not None:
            s.MultiLine = self.multi_line
        if self.number is not None:
            s.Number = self.number
        if self.password_char is not None:
            s.PasswordChar = self.password_char
        if self.read_only is not None:
            s.ReadOnly = self.read_only
        if self.scroll_bars is not None:
            s.ScrollBars = self.scroll_bars
        if self.tab_key_behavior is not None:
            s.TabKeyBehavior = self.tab_key_behavior
        if self.text is not None:
            s.Text = self.text


class HFormGeneralSet(HasHSet, Protocol):
    """HParameterSet.HFormGeneral 의 셋 Protocol."""

    FormObjType: int


@dataclass
class FormGeneral(ParameterAction):
    """양식 개체의 일반(종류) 속성을 설정한다."""

    action_id: ClassVar[str] = "FormGeneral"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HFormGeneral"
    form_obj_type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFormGeneralSet", pset)
        if self.form_obj_type is not None:
            s.FormObjType = self.form_obj_type


class HFormListBoxAttrSet(HasHSet, Protocol):
    """HParameterSet.HFormListBoxAttr 의 셋 Protocol."""

    ItemHeight: int
    Text: str
    TopIndex: int


@dataclass
class FormListBoxAttr(ParameterAction):
    """양식 목록 상자 개체의 속성을 설정한다."""

    action_id: ClassVar[str] = "FormListBoxAttr"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HFormListBoxAttr"
    item_height: int | None = None
    text: str | None = None
    top_index: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFormListBoxAttrSet", pset)
        if self.item_height is not None:
            s.ItemHeight = self.item_height
        if self.text is not None:
            s.Text = self.text
        if self.top_index is not None:
            s.TopIndex = self.top_index


class HFormObjHanjaBusuSet(HasHSet, Protocol):
    """HParameterSet.HFormObjHanjaBusu 의 셋 Protocol."""

    ResultString: str


@dataclass
class FormObjHanjaBusu(ParameterAction):
    """양식 개체 한자 부수 변환 결과를 설정한다."""

    action_id: ClassVar[str] = "FormObjHanjaBusu"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HFormObjHanjaBusu"
    result_string: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFormObjHanjaBusuSet", pset)
        if self.result_string is not None:
            s.ResultString = self.result_string


class HFormObjHanjaMeanSet(HasHSet, Protocol):
    """HParameterSet.HFormObjHanjaMean 의 셋 Protocol."""

    ResultString: str


@dataclass
class FormObjHanjaMean(ParameterAction):
    """양식 개체 한자 뜻풀이 변환 결과를 설정한다."""

    action_id: ClassVar[str] = "FormObjHanjaMean"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HFormObjHanjaMean"
    result_string: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFormObjHanjaMeanSet", pset)
        if self.result_string is not None:
            s.ResultString = self.result_string


class HFormObjInputCodeTableSet(HasHSet, Protocol):
    """HParameterSet.HFormObjInputCodeTable 의 셋 Protocol."""

    DefaultCode: int
    ResultString: str


@dataclass
class FormObjInputCodeTable(ParameterAction):
    """양식 개체 문자표(코드) 입력 결과를 설정한다."""

    action_id: ClassVar[str] = (
        "FormObjInputCodeTable"  # TODO: 런타임 검증 (셋명 기반 추정)
    )
    set_name: ClassVar[str] = "HFormObjInputCodeTable"
    default_code: int | None = None
    result_string: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFormObjInputCodeTableSet", pset)
        if self.default_code is not None:
            s.DefaultCode = self.default_code
        if self.result_string is not None:
            s.ResultString = self.result_string


class HFormObjInputHanjaSet(HasHSet, Protocol):
    """HParameterSet.HFormObjInputHanja 의 셋 Protocol."""

    InputString: str
    OneChar: int
    ResultLength: int
    ResultString: str


@dataclass
class FormObjInputHanja(ParameterAction):
    """양식 개체 한자 입력 결과를 설정한다."""

    action_id: ClassVar[str] = "FormObjInputHanja"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HFormObjInputHanja"
    input_string: str | None = None
    one_char: int | None = None
    result_length: int | None = None
    result_string: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFormObjInputHanjaSet", pset)
        if self.input_string is not None:
            s.InputString = self.input_string
        if self.one_char is not None:
            s.OneChar = self.one_char
        if self.result_length is not None:
            s.ResultLength = self.result_length
        if self.result_string is not None:
            s.ResultString = self.result_string


class HFormObjInputIdiomSet(HasHSet, Protocol):
    """HParameterSet.HFormObjInputIdiom 의 셋 Protocol."""

    ResultLength: str
    ResultString: str
    SearchString: str


@dataclass
class FormObjInputIdiom(ParameterAction):
    """양식 개체 고사성어 입력 결과를 설정한다."""

    action_id: ClassVar[str] = "FormObjInputIdiom"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HFormObjInputIdiom"
    result_length: str | None = None
    result_string: str | None = None
    search_string: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFormObjInputIdiomSet", pset)
        if self.result_length is not None:
            s.ResultLength = self.result_length
        if self.result_string is not None:
            s.ResultString = self.result_string
        if self.search_string is not None:
            s.SearchString = self.search_string


class HFormObjectAttrSet(HasHSet, Protocol):
    """HParameterSet.HFormObjectAttr 의 셋 Protocol."""

    AutoSize: int
    BackColor: int
    BackStyle: int
    BorderType: int
    Caption: str
    DrawFrame: int
    EditEnable: str
    Editable: int
    FollowContext: int
    ForeColor: int
    GroupName: str
    Height: int
    ListBoxRows: int
    ListBoxWidth: int
    MaxLength: int
    PasswordChar: str
    RadioGroupName: str
    ReadOnly: int
    TabKeyBehavior: int
    TabOrder: int
    Text: str
    TriState: int
    Value: int
    Width: int
    WordWrap: int
    name: str


@dataclass
class FormObjectAttr(ParameterAction):
    """양식 개체의 통합 속성을 설정한다."""

    action_id: ClassVar[str] = "FormObjectAttr"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HFormObjectAttr"
    auto_size: int | None = None
    back_color: int | None = None
    back_style: int | None = None
    border_type: int | None = None
    caption: str | None = None
    draw_frame: int | None = None
    edit_enable: str | None = None
    editable: int | None = None
    follow_context: int | None = None
    fore_color: int | None = None
    group_name: str | None = None
    height: int | None = None
    list_box_rows: int | None = None
    list_box_width: int | None = None
    max_length: int | None = None
    password_char: str | None = None
    radio_group_name: str | None = None
    read_only: int | None = None
    tab_key_behavior: int | None = None
    tab_order: int | None = None
    text: str | None = None
    tri_state: int | None = None
    value: int | None = None
    width: int | None = None
    word_wrap: int | None = None
    name: str | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFormObjectAttrSet", pset)
        if self.auto_size is not None:
            s.AutoSize = self.auto_size
        if self.back_color is not None:
            s.BackColor = self.back_color
        if self.back_style is not None:
            s.BackStyle = self.back_style
        if self.border_type is not None:
            s.BorderType = self.border_type
        if self.caption is not None:
            s.Caption = self.caption
        if self.draw_frame is not None:
            s.DrawFrame = self.draw_frame
        if self.edit_enable is not None:
            s.EditEnable = self.edit_enable
        if self.editable is not None:
            s.Editable = self.editable
        if self.follow_context is not None:
            s.FollowContext = self.follow_context
        if self.fore_color is not None:
            s.ForeColor = self.fore_color
        if self.group_name is not None:
            s.GroupName = self.group_name
        if self.height is not None:
            s.Height = self.height
        if self.list_box_rows is not None:
            s.ListBoxRows = self.list_box_rows
        if self.list_box_width is not None:
            s.ListBoxWidth = self.list_box_width
        if self.max_length is not None:
            s.MaxLength = self.max_length
        if self.password_char is not None:
            s.PasswordChar = self.password_char
        if self.radio_group_name is not None:
            s.RadioGroupName = self.radio_group_name
        if self.read_only is not None:
            s.ReadOnly = self.read_only
        if self.tab_key_behavior is not None:
            s.TabKeyBehavior = self.tab_key_behavior
        if self.tab_order is not None:
            s.TabOrder = self.tab_order
        if self.text is not None:
            s.Text = self.text
        if self.tri_state is not None:
            s.TriState = self.tri_state
        if self.value is not None:
            s.Value = self.value
        if self.width is not None:
            s.Width = self.width
        if self.word_wrap is not None:
            s.WordWrap = self.word_wrap
        if self.name is not None:
            s.name = self.name


class HFormScrollbarAttrSet(HasHSet, Protocol):
    """HParameterSet.HFormScrollbarAttr 의 셋 Protocol."""

    Delay: int
    LargeChange: int
    Max: int
    Min: int
    Page: int
    SmallChange: int
    Value: int
    type: int


@dataclass
class FormScrollbarAttr(ParameterAction):
    """양식 스크롤 막대 개체의 속성을 설정한다."""

    action_id: ClassVar[str] = "FormScrollbarAttr"  # TODO: 런타임 검증 (셋명 기반 추정)
    set_name: ClassVar[str] = "HFormScrollbarAttr"
    delay: int | None = None
    large_change: int | None = None
    max: int | None = None
    min: int | None = None
    page: int | None = None
    small_change: int | None = None
    value: int | None = None
    type: int | None = None

    def fill(self, pset: object) -> None:
        s = cast("HFormScrollbarAttrSet", pset)
        if self.delay is not None:
            s.Delay = self.delay
        if self.large_change is not None:
            s.LargeChange = self.large_change
        if self.max is not None:
            s.Max = self.max
        if self.min is not None:
            s.Min = self.min
        if self.page is not None:
            s.Page = self.page
        if self.small_change is not None:
            s.SmallChange = self.small_change
        if self.value is not None:
            s.Value = self.value
        if self.type is not None:
            s.type = self.type
