"""액션 빌더 work-list 스카우트: H* 파라미터셋 목록·필드·그룹 파악.

실행: uv run python tools/_scout_actions.py
"""

import re
from collections import defaultdict

from hwp_automation import generated as g

SCALAR = {2, 3, 4, 5, 8, 11, 12, 13, 17, 18, 19, 20}


def put_fields(name: str) -> list[str]:
    cls = getattr(g, name, None)
    if cls is None:
        return []
    return [f for f in cls._prop_map_put_ if f != "HSet"]


sets = [n for n, s in g.HParameterSet._prop_map_get_.items() if s[2][0] == 9]
already = {"HInsertText"}  # 이미 빌더 있음

# prefix 기반 그룹 (H + 첫 CamelCase 단어)
groups: dict[str, list[str]] = defaultdict(list)
for n in sets:
    m = re.match(r"H([A-Z][a-z0-9]+)", n)
    groups[m.group(1) if m else "기타"].append(n)

print(f"총 H* 셋: {len(sets)}개 (이미 구현: {len(already)})\n")
print("=== prefix 그룹 (셋 수 / 총 put-필드 수) ===")
big = {k: v for k, v in groups.items() if len(v) >= 2}
single = {k: v for k, v in groups.items() if len(v) == 1}
for k in sorted(big, key=lambda k: -len(big[k])):
    members = big[k]
    fcount = sum(len(put_fields(m)) for m in members)
    print(
        f"  H{k:18} {len(members):3}개 / {fcount:4} 필드  {members[:4]}{'...' if len(members) > 4 else ''}"
    )
print(
    f"\n  단독(셋 1개) prefix: {len(single)}개 → {sorted('H' + k for k in single)[:12]}..."
)

fc = sorted(len(put_fields(n)) for n in sets)
print(f"\n필드 수 분포: min={fc[0]} median={fc[len(fc) // 2]} max={fc[-1]}")
print(f"필드 0개(설정 불가) 셋: {sum(1 for c in fc if c == 0)}개")
