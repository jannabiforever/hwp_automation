"""One-off generator for hwp_automation/actions/misc9.py."""

from __future__ import annotations

import json
import re
from pathlib import Path

SPEC = Path(r"D:\dev\hwp_automation_v2\tools\_specs\misc9.json")
OUT = Path(r"D:\dev\hwp_automation_v2\hwp_automation\actions\misc9.py")

SCALARS = {"int", "float", "str", "bool"}

MODULE_DOC = (
    '"""기타 액션 빌더 (선택 옵션, 양음력 변환, 정렬, 맞춤법, 계산, 문서 정보, '
    '탭/변경 추적, 번역, 사용자 명령, 버전 정보 등)."""'
)

DESCS = {
    "SelectionOpt": "선택 영역 옵션을 설정한다.",
    "SolarToLunar": "양력 날짜를 음력으로 변환한다.",
    "Sort": "문단/필드를 정렬한다.",
    "SpellingCheck": "맞춤법 검사를 실행한다.",
    "Sum": "선택 영역의 합계/평균을 계산한다.",
    "SummaryInfo": "문서 요약(작성자/통계/시간 등) 정보를 설정한다.",
    "TabDef": "탭 정의(자동 탭 좌/우)를 설정한다.",
    "TrackChange": "변경 내용 추적 표시 옵션을 설정한다.",
    "TransTranslate": "선택 텍스트를 번역한다.",
    "UserQCommandFile": "사용자 정의 명령(빠른 명령) 파일을 불러오거나 저장한다.",
    "VersionInfo": "문서 버전(이력) 정보를 설정한다.",
    "VfsAuthentication": "가상 파일 시스템(VFS) 인증 정보를 설정한다.",
}


def snake(name: str) -> str:
    s = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", "_", name)
    s = re.sub(r"(?<=[A-Z])(?=[A-Z][a-z])", "_", s)
    return s.lower()


def main() -> None:
    data = json.loads(SPEC.read_text(encoding="utf-8"))
    out: list[str] = []
    q = '"'

    out.append(MODULE_DOC)
    out.append("")
    out.append("from __future__ import annotations")
    out.append("")
    out.append("from dataclasses import dataclass")
    out.append("from typing import ClassVar, Protocol, cast")
    out.append("")
    out.append("from .._com import HasHSet")
    out.append("from .base import ParameterAction")
    out.append("")

    builders: list[str] = []
    for e in data:
        s_set = e["set"]
        set_name = e["set_name"]
        guess = e["guess"]
        fields = [f for f in e["fields"] if f.get("type") in SCALARS]
        builders.append(guess)
        proto = s_set + "Set"

        # Protocol
        out.append("")
        out.append("class " + proto + "(HasHSet, Protocol):")
        out.append('    """HParameterSet.' + s_set + ' 의 셋 Protocol."""')
        if fields:
            out.append("")
            for f in fields:
                out.append("    " + f["com"] + ": " + f["type"])
        out.append("")
        out.append("")

        # Builder
        out.append("@dataclass")
        out.append("class " + guess + "(ParameterAction):")
        out.append('    """' + DESCS[guess] + '"""')
        out.append("")
        out.append(
            "    action_id: ClassVar[str] = "
            + q + guess + q
            + "  # TODO: 런타임 검증 (셋명 기반 추정)"
        )
        out.append("    set_name: ClassVar[str] = " + q + set_name + q)
        if fields:
            for f in fields:
                out.append("    " + snake(f["com"]) + ": " + f["type"] + " | None = None")
            out.append("")
            out.append("    def fill(self, pset: object) -> None:")
            out.append("        s = cast(" + q + proto + q + ", pset)")
            for f in fields:
                sn = snake(f["com"])
                out.append("        if self." + sn + " is not None:")
                out.append("            s." + f["com"] + " = self." + sn)
        else:
            out.append("")
            out.append("    def fill(self, pset: object) -> None: ...")
        out.append("")

    content = "\n".join(out).rstrip("\n") + "\n"
    OUT.write_text(content, encoding="utf-8")
    print("WROTE", len(content), "bytes ->", OUT)
    print("BUILDERS:", builders)


if __name__ == "__main__":
    main()
