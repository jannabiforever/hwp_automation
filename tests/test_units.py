"""단위 변환 테스트 (OS 무관 — HWP 불필요)."""

from hwp_automation import (
    hwp_to_inch,
    hwp_to_mm,
    hwp_to_pt,
    inch_to_hwp,
    mm_to_hwp,
    pt_to_hwp,
)


def test_point_exact() -> None:
    # 1 pt = 7200/72 = 100 HWPUNIT (정확)
    assert pt_to_hwp(1) == 100
    assert pt_to_hwp(10) == 1000
    assert hwp_to_pt(1000) == 10.0


def test_inch_exact() -> None:
    assert inch_to_hwp(1) == 7200
    assert hwp_to_inch(7200) == 1.0


def test_mm_rounding() -> None:
    # 10 mm = round(10 * 7200 / 25.4) = 2835
    assert mm_to_hwp(10) == 2835
    assert mm_to_hwp(0) == 0


def test_mm_roundtrip_within_tolerance() -> None:
    for mm in (1.0, 5.5, 21.0, 297.0):
        assert abs(hwp_to_mm(mm_to_hwp(mm)) - mm) < 0.01
