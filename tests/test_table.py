"""Table/Cell 도메인 객체 통합 테스트 — 실제 HWP 필요: uv run pytest -m integration.

스펙(design-analysis 부록 G)의 시나리오 T1~T10.
"""

from __future__ import annotations

import pytest

from hwp_automation import Hwp, HwpActionError, HwpTableError, InsertText, Table
from hwp_automation.actions import TableInsertLine

pytestmark = pytest.mark.integration


def test_t1_write_read_roundtrip_and_exit() -> None:
    data = [["이름", "점수"], ["홍길동", "98"], ["김철수", "85"]]
    with Hwp() as hwp:
        with hwp.insert_table(3, 2) as t:
            t.write_rows(data)
            assert t.read_rows() == data
        # with 종료 후 캐럿은 루트 리스트
        assert hwp.get_pos()[0] == 0


def test_t2_at_caret_lazy_shape() -> None:
    with Hwp() as hwp:
        created = hwp.insert_table(3, 2)
        assert created.shape == (3, 2)  # 캐시 선적재 — 스캔 없음
        grabbed = Table.at_caret(hwp)
        assert grabbed.shape == (3, 2)  # lazy 경계 스캔


def test_t3_indexing() -> None:
    with Hwp() as hwp, hwp.insert_table(2, 3) as t:
        t[0, 0].text = "a"
        t[-1, -1].text = "z"
        assert t[1, 2].text == "z"
        assert t.cell(0, 0).text == "a"
        # 공개 셀 연산도 동일한 정규화 경로 (음수 지원 + 범위 밖 IndexError)
        assert t.read_cell(-1, -1) == "z"
        with pytest.raises(IndexError):
            _ = t[2, 0]
        with pytest.raises(IndexError):
            _ = t[0, -4]
        with pytest.raises(IndexError):
            t.read_cell(5, 0)
        with pytest.raises(IndexError):
            t.write_cell(0, 3, "x")


def test_t4_exit_branches_and_nested_guard() -> None:
    with Hwp() as hwp:
        t = hwp.insert_table(2, 2)
        # 표 안 (0,0) 아닌 셀에서 중첩 생성 시도 → 차단 + 캐럿 위치 보존
        t.focus_cell(1, 1)
        saved = hwp.get_pos()
        with pytest.raises(HwpTableError):
            hwp.insert_table(2, 2)
        assert hwp.get_pos() == saved  # 거부 경로에서 캐럿이 점프하지 않는다
        # (0,0) 셀에 내용을 쓴 직후(offset>0 상태) exit — 자기 표 판정 검증
        t.write_cell(0, 0, "x")
        t.exit()
        assert hwp.get_pos()[0] == 0
        t.exit()  # 이미 루트 — no-op (계약 충족)
        assert hwp.get_pos()[0] == 0


def test_t5_structure_ops() -> None:
    with Hwp() as hwp, hwp.insert_table(2, 2) as t:
        t.write_rows([["a", "b"], ["c", "d"]])
        t.insert_rows()  # 마지막 행 뒤 append
        assert t.shape == (3, 2)
        t.insert_cols(at=0, after=False)  # 첫 열 왼쪽
        assert t.shape == (3, 3)
        # 기존 내용이 오른쪽으로 밀렸는지 (G2 방향 확정 근거)
        assert t[0, 1].text == "a"
        t.delete_row(0)  # anchor 셀이 있던 0행 삭제 — 재앵커 검증
        assert t.shape == (2, 3)
        assert t[0, 1].text == "c"
        t.delete_col(0)
        assert t.shape == (2, 2)
        assert t[0, 0].text == "c"


def test_t6_stale_handle() -> None:
    with Hwp() as hwp:
        t = hwp.insert_table(2, 2)
        t.exit()
        hwp.run("SelectAll")
        hwp.run("Delete")  # 표 소멸
        with pytest.raises(HwpTableError):
            _ = t[0, 0].text


def test_t7_empty_and_multipara_cell() -> None:
    with Hwp() as hwp, hwp.insert_table(2, 2) as t:
        assert t[0, 0].text == ""  # 빈 셀
        # 다문단 셀 (BreakPara 로 직접 구성 — setter 는 단일 문단만)
        t[1, 0].focus()
        hwp.execute(InsertText(text="p1"))
        hwp.run("BreakPara")
        hwp.execute(InsertText(text="p2"))
        assert t[1, 0].text == "p1\np2"
        # 다문단 셀도 clear 가능 (G1' 실측)
        t[1, 0].clear()
        assert t[1, 0].text == ""


def test_t8_value_errors_before_com() -> None:
    with Hwp() as hwp, hwp.insert_table(2, 2) as t:
        t.write_rows([["a", "b"], ["c", "d"]])
        with pytest.raises(ValueError, match="단일 문단"):
            t[0, 0].text = "x\ny"
        with pytest.raises(ValueError, match="행 초과"):
            t.write_rows([["1"], ["2"], ["3"]])
        with pytest.raises(ValueError, match="열 초과"):
            t.write_rows([["1", "2", "3"]])
        # 거부된 호출들이 표를 변이시키지 않았다 (사전 검증 계약)
        assert t.read_rows() == [["a", "b"], ["c", "d"]]
        t.delete_row(0)
        with pytest.raises(ValueError, match="마지막 행"):
            t.delete_row(0)
        assert t.shape == (1, 2)


def test_t9_execute_raises_try_execute_false() -> None:
    with Hwp() as hwp:
        # 표 밖에서 행 삽입 — 컨텍스트 위반 액션
        assert hwp.try_execute(TableInsertLine(side=3, count=1)) is False
        with pytest.raises(HwpActionError):
            hwp.execute(TableInsertLine(side=3, count=1))


def test_t10_no_selection_leak() -> None:
    with Hwp() as hwp:
        with hwp.insert_table(2, 2) as t:
            t[0, 0].text = "내용"
            _ = t[0, 0].text  # 읽기 후 셀렉션이 남으면 다음 삽입이 내용을 대체
        hwp.execute(InsertText(text="본문"))
        text = hwp.get_text()
        assert "내용" in text
        assert "본문" in text
