"""표 도메인 구현 차단 게이트 G1~G5 프로브 (합성 스펙 §9, 결과: *_result.json).

G1: TableCellBlock → Delete 가 셀 내용만 지우는가 (+빈 셀 재-clear 무해성)
    → 실측 결과 실패: 내용을 지우지 못함. 대안은 _probe_table_gates2.py (G1').
G2: TableInsertLine side 의 위/아래(2/3)·왼/오른쪽(0/1) 방향 — 마커 텍스트로 판독
G3: MoveToCell False 가 캐럿을 움직이지 않는가
G4: 표 소멸 후 SetPos(죽은 anchor) 반환값
G5: GetText state 3 페이로드·빈 셀 state 시퀀스·InsertText 개행 거동

실행(사용자 한글 작업 없을 때): uv run python tools/_probe_table_gates.py
"""

import contextlib
import json
import pathlib

from hwp_automation import Hwp, InsertText
from hwp_automation.actions import TableCreation, TableInsertLine

OUT: dict[str, object] = {}


def main() -> None:
    with Hwp() as hwp:
        raw = hwp._raw
        with contextlib.suppress(Exception):
            raw.SetMessageBoxMode(0x00020000)

        def fresh_table(rows: int, cols: int) -> None:
            hwp.run("Close")
            hwp.run("MoveDocEnd")
            hwp.run("BreakPara")
            hwp.execute(TableCreation(rows=rows, cols=cols))
            raw.MoveToCell(0, 0, False)

        def put(r: int, c: int, text: str) -> None:
            raw.MoveToCell(r, c, False)
            hwp.execute(InsertText(text=text))

        def read(r: int, c: int) -> str:
            """셀 텍스트 (TableCellBlock + InitScan 루프)."""
            raw.MoveToCell(r, c, False)
            hwp.run("TableCellBlock")
            raw.InitScan(0, 0x00FF, 0, 0, 0, 0)
            parts: list[str] = []
            states: list[int] = []
            try:
                for _ in range(100):
                    state, chunk = raw.GetText()
                    states.append(state)
                    if state in (0, 1, 101, 102):
                        break
                    parts.append(chunk)
            finally:
                raw.ReleaseScan()
            hwp.run("Cancel")
            OUT.setdefault("scan_states", {})[f"{r},{c}"] = states  # type: ignore[union-attr]
            return "".join(parts)

        # --- G1: TableCellBlock → Delete ---
        fresh_table(2, 2)
        put(0, 0, "OLD")
        put(0, 1, "KEEP")
        raw.MoveToCell(0, 0, False)
        hwp.run("TableCellBlock")
        hwp.run("Delete")
        hwp.run("Cancel")
        g1 = {
            "cell00_after_delete": read(0, 0),
            "cell01_untouched": read(0, 1),
        }
        # 빈 셀 재-clear 무해성
        raw.MoveToCell(0, 0, False)
        hwp.run("TableCellBlock")
        hwp.run("Delete")
        hwp.run("Cancel")
        g1["re_clear_empty_ok"] = read(0, 0) == ""
        # 표 형상 보존 (행/열이 지워지지 않았는지)
        g1["still_2x2"] = (raw.MoveToCell(1, 1, False), not raw.MoveToCell(2, 0, False))
        OUT["G1_cellblock_delete"] = g1

        # --- G2: side 방향 (행: 2/3) ---
        g2: dict[str, object] = {}
        for side in (2, 3):
            fresh_table(2, 2)
            put(0, 0, "R0")
            put(1, 0, "R1")
            raw.MoveToCell(0, 0, False)
            hwp.execute(TableInsertLine(side=side, count=1))
            g2[f"row_side{side}"] = [read(r, 0) for r in (0, 1, 2)]
        # (열: 0/1)
        for side in (0, 1):
            fresh_table(2, 2)
            put(0, 0, "C0")
            put(0, 1, "C1")
            raw.MoveToCell(0, 0, False)
            hwp.execute(TableInsertLine(side=side, count=1))
            g2[f"col_side{side}"] = [read(0, c) for c in (0, 1, 2)]
        OUT["G2_side_direction"] = g2

        # --- G3: MoveToCell False 시 캐럿 불이동 ---
        fresh_table(2, 2)
        raw.MoveToCell(1, 1, False)
        before = hwp.get_pos()
        moved = raw.MoveToCell(99, 0, False)
        OUT["G3_mtc_false_caret"] = {
            "mtc_oob": moved,
            "pos_before": before,
            "pos_after": hwp.get_pos(),
            "unchanged": hwp.get_pos() == before,
        }

        # --- G5: 스캔 state 상세 + InsertText 개행 ---
        g5: dict[str, object] = {}
        fresh_table(2, 2)
        g5["empty_cell_text"] = read(0, 0)
        put(0, 0, "p1")
        raw.MoveToCell(0, 0, False)
        hwp.run("MoveLineEnd")
        hwp.run("BreakPara")
        hwp.execute(InsertText(text="p2"))
        g5["multi_para_text"] = read(0, 0)
        put(1, 0, "a\nb")  # InsertText 개행 거동
        g5["newline_inserttext"] = read(1, 0)
        g5["states"] = OUT.get("scan_states")
        OUT["G5_scan_detail"] = g5

        # --- G4: 표 소멸 후 죽은 anchor (마지막 — 문서 전체 삭제) ---
        fresh_table(2, 2)
        raw.MoveToCell(0, 0, False)
        dead_anchor = hwp.get_pos()
        hwp.run("Close")
        hwp.run("SelectAll")
        hwp.run("Delete")
        OUT["G4_dead_anchor"] = {
            "anchor": dead_anchor,
            "setpos_ret": raw.SetPos(*dead_anchor),
            "pos_after": hwp.get_pos(),
            "mtc_after": raw.MoveToCell(0, 0, False),
        }

    pathlib.Path("tools/_probe_table_gates_result.json").write_text(
        json.dumps(OUT, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(json.dumps(OUT, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
