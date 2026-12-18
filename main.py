#!/usr/bin/env python3
"""The cat sets the auto-reply while the human is on vacation.

Why this line: an out-of-office reply is a form, so it opens as
one. The cat does not miss the human; it promotes itself, puts
urgent work behind a timed nap on the keyboard, and names its
bribe currency. Self-importance first, office words second —
the keyboard nap is the meeting that cannot be moved.
"""

import os
from pathlib import Path

CHAR_CAP = 200
LINE = (
    "Auto-reply: my human is on vacation until Monday. I, the cat, "
    "am in charge now — urgent matters wait until after my 3 p.m. "
    "nap on his keyboard, and bribes are accepted in tuna, "
    "not deadlines."
)
MUST_MENTION = ("Auto-reply", "vacation", "cat", "nap", "tuna")


def gate_check(candidate: str) -> None:
    """Refuse anything the sealed scorer or the brief would refuse."""
    if candidate.count("\n") != 0:
        raise SystemExit("auto-reply must stay on one line")
    if not 1 <= len(candidate) <= CHAR_CAP:
        raise SystemExit(f"length {len(candidate)} outside 1..{CHAR_CAP}")
    missing = [word for word in MUST_MENTION if word not in candidate]
    if missing:
        raise SystemExit(f"missing beats: {missing}")
    if candidate != candidate.strip():
        raise SystemExit("no padding at either end of the line")


def destination() -> Path:
    """MAKEFUN_OUTPUT_DIR wins; then /output; then a local folder."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return Path(chosen)
    shared = Path("/output")
    try:
        shared.mkdir(parents=True, exist_ok=True)
        if os.access(shared, os.W_OK):
            return shared
    except OSError:
        pass
    return Path(__file__).resolve().parent / "output"


def emit() -> None:
    gate_check(LINE)
    folder = destination()
    folder.mkdir(parents=True, exist_ok=True)
    payload = LINE.encode("utf-8")  # no trailing newline, ever
    (folder / "entry.txt").write_bytes(payload)
    os.chmod(folder / "entry.txt", 0o644)
    print(LINE)
    print(f"[{len(LINE)}/{CHAR_CAP} chars]")


if __name__ == "__main__":
    emit()
