"""actions/ 모듈들의 ParameterAction 빌더를 __init__.py 에 re-export."""

import pathlib
import re

actions = pathlib.Path("hwp_automation/actions")
header = (
    '"""파라미터셋 액션 빌더.\n\n'
    "각 그룹 모듈(text, table, draw, ...)이 자기 셋 Protocol과 빌더를 정의한다.\n"
    '"""\n\nfrom .base import ParameterAction\n'
)
imports: list[str] = []
allnames: list[str] = ["ParameterAction"]
for f in sorted(actions.glob("*.py")):
    if f.stem in ("__init__", "base"):
        continue
    builders = sorted(
        re.findall(
            r"^class (\w+)\(ParameterAction\):", f.read_text(encoding="utf-8"), re.M
        )
    )
    if not builders:
        continue
    imports.append(
        f"from .{f.stem} import (\n" + "".join(f"    {b},\n" for b in builders) + ")"
    )
    allnames.extend(builders)

body = (
    header
    + "\n"
    + "\n".join(imports)
    + "\n\n__all__ = [\n"
    + "".join(f'    "{n}",\n' for n in sorted(allnames))
    + "]\n"
)
(actions / "__init__.py").write_text(body, encoding="utf-8")
print(f"{len(allnames) - 1} builders re-exported from {len(imports)} modules")
