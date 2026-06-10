"""enum 값 테스트 (OS 무관 — HWP 불필요)."""

from hwp_automation import EditMode, FieldOption, FileFormat, MoveId, TextFormat
from hwp_automation.core.hwp import _split_fields


def test_strenum_is_str() -> None:
    assert FileFormat.HWP == "HWP"
    assert TextFormat.UNICODE == "UNICODE"
    # str 자리에 그대로 쓸 수 있어야 함
    assert f"{FileFormat.PDF}" == "PDF"


def test_moveid_values() -> None:
    assert MoveId.TOP_OF_FILE == 2
    assert MoveId.ROOT_LIST == 26
    assert MoveId.SCAN_POS == 201
    assert int(MoveId.LEFT_OF_CELL) == 100


def test_field_option_bits() -> None:
    assert FieldOption.NONE == 0
    assert FieldOption.CELL == 1
    assert FieldOption.CLICK_HERE == 2
    assert FieldOption.SELECTION == 4


def test_edit_mode() -> None:
    assert EditMode.READ_ONLY == 0
    assert EditMode.DISTRIBUTE == 16


def test_split_fields() -> None:
    assert _split_fields("a\x02b\x02c") == ["a", "b", "c"]
    assert _split_fields("solo") == ["solo"]
    assert _split_fields("") == []
