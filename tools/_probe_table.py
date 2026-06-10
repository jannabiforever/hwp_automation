"""표 도메인 객체 설계용 런타임 PoC 2차 (일회성).

1차 실측: TableCreate 후 캐럿 표 안(list 0→2), MoveToCell 0-based+경계 검사,
Close 로 탈출, CellBorderFill 실행 가능. 미해결 3건을 이번에 푼다:

A. 행/열 수: GetRowColCount 가 -1만 반환 → MoveToCell 경계 스캔으로 측정.
   (셀 블록 상태에서 GetRowColCount 재시도도 함께.)
B. 셀 텍스트 읽기: saveblock 이 표 전체를 반환 → 변형 3종 비교
   (TableCellBlock+saveblock / MoveToCell(select=True)+saveblock / InitScan 셀 범위)
C. TableInsertLine.side / TableDeleteLine.type 의미: 새 표를 만들어
   경계 스캔 전후 비교로 행/열·방향 판정. 표 재진입은 SetPos 로.

실행(사용자 한글 작업 없을 때): uv run python tools/_probe_table.py
"""

import contextlib
import json
import pathlib

from hwp_automation import Hwp, InsertText
from hwp_automation.actions import TableCreation, TableDeleteLine, TableInsertLine

OUT: dict[str, object] = {}


def main() -> None:
    with Hwp() as hwp:
        raw = hwp._raw
        with contextlib.suppress(Exception):
            raw.SetMessageBoxMode(0x00020000)

        def bounds() -> tuple[int, int]:
            """MoveToCell 경계 스캔으로 (rows, cols) 측정. 끝나면 (0,0) 복귀."""
            r = 0
            while raw.MoveToCell(r, 0, False):
                r += 1
            c = 0
            while raw.MoveToCell(0, c, False):
                c += 1
            raw.MoveToCell(0, 0, False)
            return (r, c)

        def fresh_table(rows: int, cols: int) -> None:
            """문서 끝에 새 표를 만들고 (0,0) 셀로 진입."""
            hwp.run("Close")
            hwp.run("MoveDocEnd")
            hwp.run("BreakPara")
            hwp.execute(TableCreation(rows=rows, cols=cols))
            raw.MoveToCell(0, 0, False)

        # --- A. 행/열 수 ---
        hwp.execute(TableCreation(rows=3, cols=2))
        OUT["bounds_3x2"] = bounds()
        hwp.run("TableCellBlock")
        OUT["rowcol_in_cellblock"] = (raw.GetRowColCount(1), raw.GetRowColCount(0))
        hwp.run("TableCellBlockExtendAbs")  # 표 전체 선택(SHIFT+F5)
        OUT["rowcol_in_extend"] = (raw.GetRowColCount(1), raw.GetRowColCount(0))
        hwp.run("Cancel")

        # --- B. 셀 텍스트 읽기 ---
        raw.MoveToCell(0, 0, False)
        hwp.execute(InsertText(text="X00"))
        raw.MoveToCell(1, 1, False)
        hwp.execute(InsertText(text="Y11"))

        raw.MoveToCell(0, 0, False)
        hwp.run("TableCellBlock")
        OUT["read_cellblock_saveblock"] = raw.GetTextFile("UNICODE", "saveblock")
        hwp.run("Cancel")

        OUT["move_select"] = raw.MoveToCell(0, 0, True)  # bSelect=True
        OUT["read_moveselect_saveblock"] = raw.GetTextFile("UNICODE", "saveblock")
        hwp.run("Cancel")

        # InitScan(범위=셀렉션) + GetText: 셀 블록 상태에서 본문 스캔
        raw.MoveToCell(0, 0, False)
        hwp.run("TableCellBlock")
        raw.InitScan(0, 0x00FF, 0, 0, 0, 0)  # scanWithinSelection
        state, text = raw.GetText()
        OUT["read_initscan"] = {"state": state, "text": text}
        raw.ReleaseScan()
        hwp.run("Cancel")

        # --- 재진입: 셀 안 GetPos 를 기억했다가 Close 후 SetPos ---
        raw.MoveToCell(1, 0, False)
        pos_in_cell = hwp.get_pos()
        OUT["pos_in_cell_1_0"] = pos_in_cell
        hwp.run("Close")
        OUT["pos_outside"] = hwp.get_pos()
        OUT["reenter_setpos"] = raw.SetPos(*pos_in_cell)
        OUT["pos_after_reenter"] = hwp.get_pos()
        OUT["movetocell_after_reenter"] = raw.MoveToCell(0, 0, False)

        # --- C. insert side / delete type ---
        ins: dict[str, object] = {}
        for side in (0, 1, 2, 3):
            fresh_table(2, 2)
            before = bounds()
            ok = hwp.try_execute(TableInsertLine(side=side, count=1))
            ins[f"side{side}"] = {"ok": ok, "before": before, "after": bounds()}
        OUT["insert_line"] = ins

        dele: dict[str, object] = {}
        for t in (0, 1):
            fresh_table(3, 3)
            before = bounds()
            ok = hwp.try_execute(TableDeleteLine(type=t))
            dele[f"type{t}"] = {"ok": ok, "before": before, "after": bounds()}
        OUT["delete_line"] = dele

    pathlib.Path("tools/_probe_table_result.json").write_text(
        json.dumps(OUT, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(json.dumps(OUT, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
