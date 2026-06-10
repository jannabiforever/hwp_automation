"""액션 빌더 스펙 추출: 222개 H* 셋의 스칼라 필드를 모듈별 JSON으로 저장.

각 Workflow 에이전트가 tools/_specs/<module>.json 만 읽고 빌더 모듈을 작성한다.
실행: uv run python tools/_extract_specs.py
"""

import json
import pathlib
import re
import sys

from hwp_automation import generated as g

# 스칼라 VT만 (dispatch 9 / variant 12 / unknown 13 은 빌더 인자에서 제외)
VT_PY = {
    2: "int",
    3: "int",
    4: "float",
    5: "float",
    8: "str",
    11: "bool",
    17: "int",
    18: "int",
    19: "int",
    20: "int",
}


def scalar_fields(name: str) -> list[dict[str, str]]:
    cls = getattr(g, name, None)
    if cls is None:
        return []
    get = cls._prop_map_get_
    out: list[dict[str, str]] = []
    for f in cls._prop_map_put_:
        if f == "HSet":
            continue
        spec = get.get(f)
        if spec and spec[2][0] in VT_PY:
            out.append({"com": f, "type": VT_PY[spec[2][0]]})
    return out


sets = [
    n
    for n, s in g.HParameterSet._prop_map_get_.items()
    if s[2][0] == 9 and n != "HInsertText"
]

groups: dict[str, list[str]] = {}
for n in sets:
    m = re.match(r"H([A-Z][a-z0-9]+)", n)
    groups.setdefault(m.group(1).lower() if m else "misc", []).append(n)

# 셋 3개 이상 prefix → 개별 모듈, 나머지는 misc 청크(12개씩)
modules: list[tuple[str, list[str]]] = []
small: list[str] = []
for k, mem in sorted(groups.items(), key=lambda kv: (-len(kv[1]), kv[0])):
    if len(mem) >= 3:
        modules.append((k, mem))
    else:
        small.extend(mem)
for i in range(0, len(small), 12):
    modules.append((f"misc{i // 12 + 1}", small[i : i + 12]))

specdir = pathlib.Path("tools/_specs")
specdir.mkdir(exist_ok=True)
names: list[str] = []
for mod, mem in modules:
    data = [
        {
            "set": s,
            "set_name": s,
            "guess": s[1:] if s.startswith("H") else s,  # action_id/빌더명 추정
            "fields": scalar_fields(s),
        }
        for s in mem
    ]
    (specdir / f"{mod}.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    names.append(mod)

print(json.dumps(names))  # stdout: Workflow args 용 모듈명 배열
print(
    f"\n모듈 {len(modules)}개, 셋 {sum(len(m) for _, m in modules)}개", file=sys.stderr
)
for mod, mem in modules:
    print(f"  {mod:14} {len(mem):3}개", file=sys.stderr)
