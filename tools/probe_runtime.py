"""런타임 휴리스틱 검증: EnsureDispatch로 띄운 실제 HWP 객체의 타입 확인.

win32com은 dispatch 반환 시 객체의 실제 CLSID로 클래스를 결정하므로,
type(obj).__name__ 이 dispatch 그래프의 ground truth가 된다.

실행: uv run python tools/probe_runtime.py
주의: 실제 HWP 프로세스를 띄웠다가 종료한다.
"""

import pythoncom
import win32com.client as win32

from hwp_automation import generated as g

# genstub.py 휴리스틱 예측 (HIT 9개)
HIT_PRED = {
    "CharShape": "HCharShape",
    "ParaShape": "HParaShape",
    "XHwpDocuments": "IXHwpDocuments",
    "XHwpWindows": "IXHwpWindows",
    "XHwpMessageBox": "IXHwpMessageBox",
    "EngineProperties": "HEngineProperties",
    "ViewProperties": "HViewProperties",
    "HAction": "HAction",
    "HParameterSet": "HParameterSet",
}
# 휴리스틱 MISS (실제 타입 미상)
MISS = [
    "Application",
    "CellShape",
    "CurSelectedCtrl",
    "HeadCtrl",
    "LastCtrl",
    "ParentCtrl",
    "XHwpODBC",
]


def typename(obj: object) -> str | None:
    return None if obj is None else type(obj).__name__


def safe_attr(obj: object, name: str) -> str | None:
    try:
        return typename(getattr(obj, name))
    except Exception as e:  # noqa: BLE001
        return f"ERR:{type(e).__name__}"


def main() -> None:
    pythoncom.CoInitialize()
    hwp = win32.gencache.EnsureDispatch("HWPFrame.HwpObject")
    try:
        try:
            hwp.RegisterModule("FilePathCheckDLL", "FilePathCheckerModule")
        except Exception as e:  # noqa: BLE001
            print(f"(RegisterModule warn: {e})")
        try:
            hwp.XHwpWindows.Item(0).Visible = False
        except Exception as e:  # noqa: BLE001
            print(f"(visible warn: {e})")

        print(f"root: {typename(hwp)}\n")

        print("=== HIT 검증 (예측 vs 실제) ===")
        for attr, pred in HIT_PRED.items():
            actual = safe_attr(hwp, attr)
            mark = "OK  " if actual == pred else "DIFF"
            print(f"  [{mark}] {attr:18} 예측={pred:18} 실제={actual}")

        print("\n=== MISS 실제 타입 ===")
        for attr in MISS:
            print(f"  {attr:18} 실제={safe_attr(hwp, attr)}")

        print("\n=== HParameterSet → H* 전수 검증 (223개) ===")
        pset = hwp.HParameterSet
        names = [n for n, s in g.HParameterSet._prop_map_get_.items() if s[2][0] == 9]
        diffs: list[tuple[str, str | None]] = []
        for name in names:
            actual = safe_attr(pset, name)
            if actual != name:
                diffs.append((name, actual))
        print(
            f"  {len(names)}개 중 일치 {len(names) - len(diffs)}, 불일치 {len(diffs)}"
        )
        for n, a in diffs:
            print(f"    DIFF {n:24} -> {a}")
    finally:
        try:
            hwp.Quit()
        except Exception:  # noqa: BLE001
            pass
        pythoncom.CoUninitialize()


if __name__ == "__main__":
    main()
