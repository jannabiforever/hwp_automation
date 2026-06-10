"""액션 ID ↔ 파라미터셋 페어링 런타임 전수 프로브 (CreateAction 오라클).

IHwpObject.CreateAction(actid)는 액션이 없으면 실패하고, 성공하면
IDHwpAction.SetID 가 그 액션의 정식 파라미터셋 ID(ground truth)를 준다.
GetDefault 반환값(컨텍스트 의존)보다 강한 증거이므로 이것으로
빌더의 action_id 와 set_name 페어링을 최종 확정한다.

검증 대상: 모든 빌더의 action_id + 결정 테이블의 alternates.
Hwp 파사드를 사용하므로 '우리가 띄운' 인스턴스만 쓰고 우리 PID만 정리한다.

실행(사용자 한글 작업이 없을 때): uv run python tools/_probe_action_pairing.py
결과: tools/_probe_result.json
"""

import contextlib
import json
import pathlib

import hwp_automation.actions as actions_pkg
from hwp_automation import Hwp
from hwp_automation.actions.base import ParameterAction


def main() -> None:
    decisions = json.loads(
        pathlib.Path("tools/_builder_decisions.json").read_text(encoding="utf-8")
    )["builders"]

    builders = {
        obj.__name__: obj
        for name in actions_pkg.__all__
        if isinstance(obj := getattr(actions_pkg, name), type)
        and issubclass(obj, ParameterAction)
        and obj is not ParameterAction
    }

    # 액션 ID → 기대 셋 이름(H 제외). 빌더 본인 + 결정 테이블 alternates.
    targets: dict[str, str | None] = {}
    for cls in builders.values():
        targets[cls.action_id] = cls.set_name.removeprefix("H")
    for bname, d in decisions.items():
        expected = (
            builders[bname].set_name.removeprefix("H") if bname in builders else None
        )
        for alt in d.get("alternates", []):
            targets.setdefault(alt, expected)

    with Hwp() as hwp:
        raw = hwp._raw
        result: dict[str, dict[str, object]] = {}
        for aid, expected_set in sorted(targets.items()):
            entry: dict[str, object] = {"expected_set": expected_set}
            try:
                act = raw.CreateAction(aid)
                set_id = act.SetID
                entry["exists"] = True
                entry["set_id"] = set_id
                entry["match"] = (
                    None if expected_set is None else set_id == expected_set
                )
            except Exception as e:
                entry["exists"] = False
                entry["error"] = type(e).__name__
            result[aid] = entry

    ok = sum(1 for v in result.values() if v.get("match") is True)
    mismatch = [k for k, v in result.items() if v.get("match") is False]
    missing = [k for k, v in result.items() if not v.get("exists")]
    pathlib.Path("tools/_probe_result.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(
        f"프로브 {len(result)}개: 페어링 일치 {ok}, 불일치 {len(mismatch)}, 액션 없음 {len(missing)}"
    )
    for k in mismatch:
        print(
            f"  MISMATCH {k}: 실제 셋 = {result[k]['set_id']} (기대 {result[k]['expected_set']})"
        )
    for k in missing:
        print(f"  MISSING  {k}")


if __name__ == "__main__":
    with contextlib.suppress(KeyboardInterrupt):
        main()
