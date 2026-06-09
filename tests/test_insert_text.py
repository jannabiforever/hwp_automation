"""InsertText 빌더 통합 테스트 — round-trip 검증.

실제 HWP 인스턴스가 필요하다: uv run pytest -m integration
"""

import pytest

from hwp_automation import Hwp, InsertText

pytestmark = pytest.mark.integration

SAMPLE = "안녕하세요, 타입 안전 자동화"


def test_insert_text_roundtrip() -> None:
    with Hwp() as hwp:
        assert hwp.execute(InsertText(text=SAMPLE))
        text = hwp.get_text()
    assert SAMPLE in text
