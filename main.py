"""Write one short family scene to /output/entry.txt.

Competition: u-shino-make-the-ai-judge-feel-proud-a-family-scene-ee2e3fa2
("Make the AI Judge Feel Proud: A Family Scene").

The scene is a single original line: a small domestic moment, warm and
heartfelt, with a light, recognisable funny turn.
"""

import os
from pathlib import Path

SCENE = (
    'Our daughter "helped" cook dinner by eating half the cheese straight '
    "from the bag, and Dad sets three plates now. The recipe still says "
    "serves four, but the missing serving is a family tradition."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(SCENE, encoding="utf-8")


if __name__ == "__main__":
    main()
