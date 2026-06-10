"""HWP 길이 단위 변환.

HWP API 는 길이를 HWPUNIT(= 1/7200 인치)으로 다룬다(ParameterSetObject 부록).
㎜·pt 와 혼동하면 런타임에만 드러나므로, 변환을 명시 함수로 격리한다.

- 1 inch = 7200 HWPUNIT
- 1 pt   = 7200/72 = 100 HWPUNIT (정확)
- 1 mm   = 7200/25.4 ≈ 283.4646 HWPUNIT

COM 의 ``MiliToHwpUnit``/``PointToHwpUnit`` 와 동일한 정의이나, 이 함수들은
순수 파이썬이라 HWP 없이도(CI) 검증·사용할 수 있다.
"""

from __future__ import annotations

from typing import NewType

HwpUnit = NewType("HwpUnit", int)

_PER_INCH = 7200
_PER_POINT = _PER_INCH / 72  # = 100.0
_PER_MM = _PER_INCH / 25.4


def pt_to_hwp(point: float) -> HwpUnit:
    """포인트 → HWPUNIT."""
    return HwpUnit(round(point * _PER_POINT))


def mm_to_hwp(mili: float) -> HwpUnit:
    """밀리미터 → HWPUNIT."""
    return HwpUnit(round(mili * _PER_MM))


def inch_to_hwp(inch: float) -> HwpUnit:
    """인치 → HWPUNIT."""
    return HwpUnit(round(inch * _PER_INCH))


def hwp_to_pt(unit: int) -> float:
    """HWPUNIT → 포인트."""
    return unit / _PER_POINT


def hwp_to_mm(unit: int) -> float:
    """HWPUNIT → 밀리미터."""
    return unit / _PER_MM


def hwp_to_inch(unit: int) -> float:
    """HWPUNIT → 인치."""
    return unit / _PER_INCH
