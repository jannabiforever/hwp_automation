"""HWP 자동화 라이브러리 — 타입 안전 파사드."""

from .actions import InsertText, ParameterAction
from .core.hwp import Hwp
from .enums import (
    EditMode,
    FieldNumber,
    FieldOption,
    FileFormat,
    MoveId,
    TextFormat,
)
from .errors import HwpActionError, HwpComError, HwpError
from .units import (
    HwpUnit,
    hwp_to_inch,
    hwp_to_mm,
    hwp_to_pt,
    inch_to_hwp,
    mm_to_hwp,
    pt_to_hwp,
)

__all__ = [
    "EditMode",
    "FieldNumber",
    "FieldOption",
    "FileFormat",
    "Hwp",
    "HwpActionError",
    "HwpComError",
    "HwpError",
    "HwpUnit",
    "InsertText",
    "MoveId",
    "ParameterAction",
    "TextFormat",
    "hwp_to_inch",
    "hwp_to_mm",
    "hwp_to_pt",
    "inch_to_hwp",
    "mm_to_hwp",
    "pt_to_hwp",
]
