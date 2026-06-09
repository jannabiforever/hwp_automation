"""generated.py prop map → .pyi 스텁 생성기 (PoC).

핵심 검증: dispatch(VT_DISPATCH=9) 반환의 구체 클래스를 '이름 휴리스틱'으로 복원해
basedpyright strict에서 dispatch 체인이 흐르게 만든다.

실행: uv run python tools/genstub.py
출력: hwp_automation/generated.pyi  (PoC 타겟 3개 클래스만)
부가: IHwpObject 전체 dispatch 속성의 휴리스틱 적중률을 stderr로 리포트.
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

from hwp_automation import generated as g

# PoC 검증 대상: IHwpObject → HParameterSet → HCharShape 체인
TARGETS: tuple[str, ...] = ("IHwpObject", "HParameterSet", "HCharShape")

# COM VARTYPE → Python 타입 문자열
SCALAR: dict[int, str] = {
    2: "int",  # VT_I2
    3: "int",  # VT_I4
    4: "float",  # VT_R4
    5: "float",  # VT_R8
    8: "str",  # VT_BSTR
    11: "bool",  # VT_BOOL
    12: "Any",  # VT_VARIANT
    13: "object",  # VT_UNKNOWN
    17: "int",  # VT_UI1
    18: "int",  # VT_UI2
    19: "int",  # VT_UI4
    20: "int",  # VT_I8
    24: "None",  # VT_VOID
}

ALL: set[str] = {n for n in dir(g) if isinstance(getattr(g, n), type)}
TARGET_SET: set[str] = set(TARGETS)


def candidates(name: str):
    """dispatch 반환 클래스 후보 이름 (이름 휴리스틱)."""
    yield name
    yield "H" + name
    yield "I" + name  # XHwpDocuments → IXHwpDocuments 등
    yield "ID" + name


def resolve_in(name: str, pool: set[str]) -> str | None:
    for c in candidates(name):
        if c in pool:
            return c
    return None


def prop_type(spec: Any) -> str:
    """prop map 엔트리 (dispid, invkind, (vt, flags), argTypes, name, _) → 타입 문자열."""
    vt: int = spec[2][0]
    if vt == 9:  # VT_DISPATCH: PoC 타겟 집합 안에서만 실제 클래스로 매핑
        return resolve_in(spec[4], TARGET_SET) or "Any"
    return SCALAR.get(vt, "Any")


def gen_class(name: str) -> str:
    cls = getattr(g, name)
    lines = [f"class {name}:"]
    for prop, spec in sorted(cls._prop_map_get_.items()):
        lines.append(f"    {prop}: {prop_type(spec)}")
    if len(lines) == 1:
        lines.append("    ...")
    return "\n".join(lines)


def main() -> None:
    body = "\n\n\n".join(gen_class(n) for n in TARGETS)
    text = (
        "# AUTO-GENERATED PoC stub — do not edit by hand.\n"
        "from typing import Any\n\n\n" + body + "\n"
    )
    dst = Path("hwp_automation/generated.pyi")
    dst.write_text(text, encoding="utf-8")
    print(f"wrote {dst} ({len(text.splitlines())} lines)")

    # --- 부가: 개선 휴리스틱(전체 클래스 대상) 적중률 ---
    disp = [(n, s) for n, s in g.IHwpObject._prop_map_get_.items() if s[2][0] == 9]
    hits = [(n, resolve_in(n, ALL)) for n, _ in disp]
    n_hit = sum(1 for _, r in hits if r)
    print(
        f"\n[IHwpObject] dispatch 속성 {len(disp)}개 — 개선 휴리스틱 적중 {n_hit}/{len(disp)}",
        file=sys.stderr,
    )
    for name, r in hits:
        mark = f"-> {r}" if r else "MISS (TypeLib 필요)"
        print(f"  {name:18} {mark}", file=sys.stderr)


if __name__ == "__main__":
    main()
