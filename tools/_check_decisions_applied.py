"""결정 테이블(_builder_decisions.json)이 actions/ 에 정확히 반영됐는지 전수 대조.

실행: uv run python tools/_check_decisions_applied.py
"""

import json
import pathlib
import re
import sys


def main() -> int:
    decisions = json.loads(
        pathlib.Path("tools/_builder_decisions.json").read_text(encoding="utf-8")
    )["builders"]

    # 현재 코드의 빌더 → action_id 수집
    actual: dict[str, str] = {}
    for f in pathlib.Path("hwp_automation/actions").glob("*.py"):
        if f.stem in ("__init__", "base"):
            continue
        src = f.read_text(encoding="utf-8")
        for m in re.finditer(
            r"^class (\w+)\(ParameterAction\):.*?action_id: ClassVar\[str\] = (?:\(\s*)?\"([^\"]+)\"",
            src,
            re.M | re.S,
        ):
            actual[m.group(1)] = m.group(2)

    problems: list[str] = []
    for name, d in decisions.items():
        verdict = d["verdict"]
        if verdict.startswith("remove"):
            if name in actual:
                problems.append(f"{name}: 제거 대상인데 코드에 존재")
        elif verdict == "fix":
            if name not in actual:
                problems.append(f"{name}: 코드에 없음 (fix 대상)")
            elif actual[name] != d["action_id"]:
                problems.append(
                    f"{name}: action_id={actual[name]!r} (기대 {d['action_id']!r})"
                )
        else:  # confirm / confirm-note / doc-keep / unverified — id 불변
            if name not in actual:
                problems.append(f"{name}: 코드에 없음 ({verdict})")
            elif actual[name] != name:
                problems.append(
                    f"{name}: action_id={actual[name]!r} (기대 {name!r} 불변)"
                )

    for name in actual:
        if name not in decisions:
            problems.append(f"{name}: 결정 테이블에 없는 빌더")

    n_decided = sum(
        1 for d in decisions.values() if not d["verdict"].startswith("remove")
    )
    print(f"코드 빌더 {len(actual)}개 / 결정상 잔존 {n_decided}개")
    if problems:
        print(f"문제 {len(problems)}건:")
        for p in problems:
            print(f"  {p}")
        return 1
    print("전수 대조 통과 — 결정 테이블과 코드 상태 일치")
    return 0


if __name__ == "__main__":
    sys.exit(main())
