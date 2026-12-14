"""The Funniest One-Line Late Excuse — make.fun entry.

Writes one single-sentence excuse (1-160 UTF-8 characters) to
/output/entry.txt, honouring MAKEFUN_OUTPUT_DIR when set.
"""
import os

ENTRY = (
    "Sorry I'm late; my alarm kept hitting snooze on me, "
    "then acted shocked when I finally showed up awake."
)


def validate(entry: str) -> str:
    """Gate: one sentence, 1-160 UTF-8 characters, not only whitespace."""
    assert 1 <= len(entry) <= 160, len(entry)
    assert entry.strip()
    assert entry.count(".") == 1 and entry.endswith(".")
    return entry


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
