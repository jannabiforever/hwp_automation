"""후속 프로브 2 (일회성): 별칭 의심 페어링의 필드 수준 검증.

CreateAction(aid) → CreateSet() → GetDefault(set) 후, 빌더 Protocol의 각 필드가
실제 셋에 ItemExist 하는지 확인한다. SetID 문자열 비교의 별칭 함정
(예: HHncMessageBox의 SetID가 'MessageBox')을 우회하는 결정적 검증.

주의: GetDefault 는 일부 액션에서 모달 대화상자를 띄운다(예: '태그 입력 후
시도하세요'). SetMessageBoxMode 로 자동 처리하지 않으면 블로킹된다.

실행(사용자 한글 작업 없을 때): uv run python tools/_probe_followup.py
"""

import contextlib
import json
import pathlib

from hwp_automation import Hwp

# 액션 ID → (검증할 빌더 셋 이름, Protocol 필드들)
TARGETS: dict[str, tuple[str, list[str]]] = {
    "MessageBox": ("HHncMessageBox", ["Caption", "Flag", "Result", "string"]),
    "FormObjInputCodeTable": (
        "HFormObjInputCodeTable",
        ["DefaultCode", "ResultString"],
    ),
    "PresentationRange": ("HPresentationRange", ["ExistPresentation"]),
    "ShapeObjComment": (
        "HShapeObjComment",
        ["EditShapeObjCommentFlag", "EditShapeObjCommentStr"],
    ),
    "ImportCellData": (
        "HImportCellData",
        ["AutoCreateDocument", "Filepath", "RowHeader"],
    ),
    "InsertChart": (
        "HChartObjShape",
        ["ChartDataDialogDisable", "ChartGroup", "ChartIndex"],
    ),
    "FileOpen": (
        "HFileOpenSave",
        ["filename", "Format", "OpenFlag", "OpenReadOnly", "Argument", "Attributes"],
    ),
    "FileSaveAs": (
        "HFileOpenSave",
        ["filename", "Format", "OpenFlag", "Argument", "Attributes"],
    ),
    "FileTemplate": (
        "HFileOpen",
        ["OpenFileName", "OpenFormat", "OpenFlag", "Argument"],
    ),
    "SearchForeign": ("HSearchForeign", []),
}


def main() -> None:
    out: dict[str, dict[str, object]] = {}
    with Hwp() as hwp:
        raw = hwp._raw
        with contextlib.suppress(Exception):
            raw.SetMessageBoxMode(0x00020000)  # 모달 대화상자 자동 처리
        for aid, (set_name, fields) in TARGETS.items():
            entry: dict[str, object] = {"builder_set": set_name}
            try:
                act = raw.CreateAction(aid)
                s = act.CreateSet()
                act.GetDefault(s)
                entry["set_id"] = s.SetID
                entry["fields"] = {f: bool(s.ItemExist(f)) for f in fields}
            except Exception as e:
                entry["error"] = f"{type(e).__name__}: {e}"
            out[aid] = entry

    pathlib.Path("tools/_probe_followup_result.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    for aid, v in out.items():
        print(f"{aid:24} -> {v}")


if __name__ == "__main__":
    main()
