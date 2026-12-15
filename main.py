import os
from pathlib import Path

HOLIDAY = (
    "Teaspoon Toast Day: raise your smallest spoon to one tiny win today, "
    "clink it gently against your cup, and sip like it truly mattered."
)


def main():
    assert len(HOLIDAY) <= 140, "holiday must fit in 140 characters"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(HOLIDAY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
