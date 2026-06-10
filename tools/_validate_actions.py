"""action_id 유효성 전수 검증.

Hwp 파사드를 사용해 '우리가 띄운 인스턴스'에서만 GetDefault 를 호출하고,
종료 시 파사드가 우리 PID 만 정리한다(사용자가 작업 중인 한글은 절대 안 건드림).

실행: uv run python tools/_validate_actions.py
결과: tools/_validate_result.json
"""

import contextlib
import json
import pathlib

import hwp_automation.actions as actions_pkg
from hwp_automation import Hwp
from hwp_automation.actions.base import ParameterAction


def main() -> None:
    builders = [
        obj
        for name in actions_pkg.__all__
        if isinstance(obj := getattr(actions_pkg, name), type)
        and issubclass(obj, ParameterAction)
        and obj is not ParameterAction
    ]

    with Hwp() as hwp:
        raw = hwp._raw
        with contextlib.suppress(Exception):
            raw.SetMessageBoxMode(0x00020000)  # 모달 대화상자 자동 처리

        ok: list[str] = []
        fail: list[dict[str, str]] = []
        for cls in sorted(builders, key=lambda c: c.__name__):
            aid, sname = cls.action_id, cls.set_name
            try:
                pset = getattr(raw.HParameterSet, sname)
                ret = raw.HAction.GetDefault(aid, pset.HSet)
                if ret:
                    ok.append(cls.__name__)
                else:
                    fail.append(
                        {
                            "builder": cls.__name__,
                            "action_id": aid,
                            "set": sname,
                            "why": "GetDefault=False",
                        }
                    )
            except Exception as e:
                fail.append(
                    {
                        "builder": cls.__name__,
                        "action_id": aid,
                        "set": sname,
                        "why": type(e).__name__,
                    }
                )

        pathlib.Path("tools/_validate_result.json").write_text(
            json.dumps({"ok": ok, "fail": fail}, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        print(f"빌더 {len(builders)}개: 유효 {len(ok)}, 의심 {len(fail)}")
        for f in fail:
            print(
                f"  FAIL {f['builder']:30} action_id={f['action_id']:26} ({f['why']})"
            )


if __name__ == "__main__":
    main()
