"""표 도메인 게이트 G1' 재프로브 (일회성): 셀 내용 지우기 대안 시퀀스.

1차 G1 실패: TableCellBlock → Delete 는 셀 내용을 지우지 못함 ("OLD" 잔존).
대안 후보를 차례로 실측한다 (셀 안 텍스트 선택 → Delete):

A. MoveListBegin → MoveSelListEnd → Delete   (리스트 처음~끝 텍스트 선택)
B. TableCellBlock → Erase                     (Erase 액션은 SelectionOpt 셋)
C. SelectAll(셀 안에서) → Delete              (셀 내 SelectAll 범위 실측 겸용)

실행(사용자 한글 작업 없을 때): uv run python tools/_probe_table_gates.py
"""

import contextlib
import json
import pathlib

from hwp_automation import Hwp, InsertText
from hwp_automation.actions import TableCreation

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
            raw.MoveToCell(r, c, False)
            hwp.run("TableCellBlock")
            raw.InitScan(0, 0x00FF, 0, 0, 0, 0)
            parts: list[str] = []
            try:
                for _ in range(100):
                    state, chunk = raw.GetText()
                    if state in (0, 1, 101, 102):
                        break
                    parts.append(chunk)
            finally:
                raw.ReleaseScan()
            hwp.run("Cancel")
            return "".join(parts)

        # A. MoveListBegin → MoveSelListEnd → Delete
        fresh_table(2, 2)
        put(0, 0, "OLD")
        put(0, 1, "KEEP")
        raw.MoveToCell(0, 0, False)
        hwp.run("MoveListBegin")
        hwp.run("MoveSelListEnd")
        hwp.run("Delete")
        OUT["A_listsel_delete"] = {
            "cleared": read(0, 0),
            "neighbor": read(0, 1),
            "shape_kept": (
                raw.MoveToCell(1, 1, False),
                not raw.MoveToCell(2, 0, False),
            ),
        }
        # A-2: 빈 셀 재실행 무해성
        raw.MoveToCell(0, 0, False)
        hwp.run("MoveListBegin")
        hwp.run("MoveSelListEnd")
        hwp.run("Delete")
        OUT["A_re_clear_empty"] = {
            "cleared": read(0, 0),
            "neighbor": read(0, 1),
            "shape_kept": (
                raw.MoveToCell(1, 1, False),
                not raw.MoveToCell(2, 0, False),
            ),
        }
        # A-3: 다문단 셀에서도 동작하는가
        put(1, 0, "p1")
        raw.MoveToCell(1, 0, False)
        hwp.run("MoveLineEnd")
        hwp.run("BreakPara")
        hwp.execute(InsertText(text="p2"))
        raw.MoveToCell(1, 0, False)
        hwp.run("MoveListBegin")
        hwp.run("MoveSelListEnd")
        hwp.run("Delete")
        OUT["A_multipara_clear"] = {"cleared": read(1, 0), "neighbor": read(0, 1)}

        # B. TableCellBlock → Erase
        fresh_table(2, 2)
        put(0, 0, "OLD")
        put(0, 1, "KEEP")
        raw.MoveToCell(0, 0, False)
        hwp.run("TableCellBlock")
        hwp.run("Erase")
        hwp.run("Cancel")
        OUT["B_cellblock_erase"] = {
            "cleared": read(0, 0),
            "neighbor": read(0, 1),
            "shape_kept": (
                raw.MoveToCell(1, 1, False),
                not raw.MoveToCell(2, 0, False),
            ),
        }

        # C. 셀 안 SelectAll → Delete (SelectAll 의 범위 실측 겸용)
        fresh_table(2, 2)
        put(0, 0, "OLD")
        put(0, 1, "KEEP")
        raw.MoveToCell(0, 0, False)
        hwp.run("SelectAll")
        hwp.run("Delete")
        OUT["C_selectall_delete"] = {
            "cleared": read(0, 0),
            "neighbor": read(0, 1),
            "shape_kept": (
                raw.MoveToCell(1, 1, False),
                not raw.MoveToCell(2, 0, False),
            ),
        }

    pathlib.Path("tools/_probe_table_gates_result2.json").write_text(
        json.dumps(OUT, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(json.dumps(OUT, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
