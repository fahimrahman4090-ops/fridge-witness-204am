"""What Your Smart Fridge Judges You For at 2 AM — the witness.

Entry for make.fun bounty
``u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054``.

One group-chat sentence built for punchline timing: the timestamp and
fourth opening set the scene, the untouched chicken proves nothing has
changed, and the fridge's new job title lands last. Pure standard
library; writes the line to ``/output/entry.txt``.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 180

# Framed as a family group-chat update, because that is where the
# fridge is posting; the comedy is in its exhausted official tone.
HEADER = "Family update, 2:04 a.m.: fourth opening,"
EVIDENCE = "same untouched chicken, same hopeful stare —"
PAYOFF = "congratulations, I am no longer a fridge, I am a witness."


def build_entry() -> str:
    """Assemble the fridge's message exactly as it will be judged."""
    return " ".join((HEADER, EVIDENCE, PAYOFF))


def validate(entry: str) -> None:
    """Fail loudly rather than submit a line the gate would reject."""
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if "\n" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, gate allows {MAX_CHARS}")
    if "fourth opening" not in entry or "2:04 a.m." not in entry:
        raise ValueError("line must keep the fourth-opening-at-2-AM premise")


def main() -> None:
    entry = build_entry()
    validate(entry)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry, encoding="utf-8")
    print(f"wrote {len(entry)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
