"""Emit one deadpan real-life error message for the harness.

The entry is a fixed, original string: no input, no randomness, and
no network. It is validated against the gate contract (UTF-8 text of
1 to 180 characters, one sentence of at most 25 words) before it is
written to /output/entry.txt.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MIN_LENGTH = 1
MAX_LENGTH = 180
MAX_WORDS = 25

ENTRY = (
    "Error 0xLID_MISMATCH: fourteen containers, fourteen lids, "
    "and somehow zero legally compatible pairs in the entire drawer."
)


def validate(candidate: str) -> str:
    """Return the candidate only when it obeys the entry contract."""
    if not isinstance(candidate, str):
        raise TypeError("entry must be text")
    if candidate != candidate.strip():
        raise ValueError("entry must not carry surrounding whitespace")
    if "\n" in candidate or "\r" in candidate:
        raise ValueError("entry must occupy exactly one line")
    if not MIN_LENGTH <= len(candidate) <= MAX_LENGTH:
        raise ValueError(
            f"entry length {len(candidate)} outside "
            f"{MIN_LENGTH} to {MAX_LENGTH} characters"
        )
    if len(candidate.split()) > MAX_WORDS:
        raise ValueError("entry exceeds the 25 word limit")
    if candidate.count(".") != 1 or not candidate.endswith("."):
        raise ValueError("entry must be a single sentence")
    return candidate


def main() -> int:
    message = validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(message + "\n", encoding="utf-8")
    print(message)
    print(f"words={len(message.split())} chars={len(message)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
