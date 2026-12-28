"""Makes one zip per skill for a release: dist/<skill>.zip holding the folder <skill>/.

    python tools/zip_skills.py
"""

from __future__ import annotations

import pathlib
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent


def zip_skills(out: pathlib.Path) -> list[pathlib.Path]:
    out.mkdir(parents=True, exist_ok=True)
    made = []
    for folder in sorted(path.parent for path in (ROOT / "skills").glob("*/SKILL.md")):
        target = out / f"{folder.name}.zip"
        with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
            for file in sorted(folder.rglob("*")):
                if file.is_file():
                    archive.write(file, f"{folder.name}/{file.relative_to(folder).as_posix()}")
        made.append(target)
    return made


if __name__ == "__main__":
    for path in zip_skills(ROOT / "dist"):
        print(path.relative_to(ROOT))
