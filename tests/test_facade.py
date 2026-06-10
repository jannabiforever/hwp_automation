"""파사드 표면 통합 테스트 — 실제 HWP 필요: uv run pytest -m integration."""

from __future__ import annotations

from typing import TYPE_CHECKING

import pytest

from hwp_automation import Hwp, InsertText, MoveId

if TYPE_CHECKING:
    from pathlib import Path

pytestmark = pytest.mark.integration


def test_save_as_open_roundtrip(tmp_path: Path) -> None:
    path = tmp_path / "roundtrip.hwp"
    sample = "라운드트립 본문"
    with Hwp() as hwp:
        assert hwp.execute(InsertText(text=sample))
        assert hwp.save_as(str(path))
    assert path.exists()

    with Hwp() as hwp:
        assert hwp.open(str(path))
        assert sample in hwp.get_text()


def test_field_roundtrip() -> None:
    with Hwp() as hwp:
        assert hwp.create_field("name1", direction="이름")
        hwp.put_field_text("name1", "홍길동")
        assert hwp.field_exist("name1")
        assert "name1" in hwp.get_field_list()
        assert hwp.get_field_text("name1") == "홍길동"


def test_pos_and_move() -> None:
    with Hwp() as hwp:
        assert hwp.execute(InsertText(text="abc"))
        end = hwp.get_pos()
        assert len(end) == 3
        assert hwp.move_pos(MoveId.TOP_OF_FILE)
        top = hwp.get_pos()
        assert top != end  # 캐럿이 실제로 이동했다
        assert top[1] == 0  # 첫 문단으로


def test_run_simple_action() -> None:
    with Hwp() as hwp:
        assert hwp.execute(InsertText(text="hello"))
        hwp.run("MoveDocBegin")  # 예외 없이 통과하면 성공
        assert hwp.get_pos()[1] == 0  # 첫 문단으로 이동
