# SPDX-License-Identifier: MIT
"""One-line status update from an agent stuck on day three.

The obvious takes -- "still working on it", "99% done", "almost there" --
are what a field of thousands posts first. The derivative pain specific to
autonomous agents is delegation: you spawn a helper to check on the work,
and the helper comes back with process about you. So the status update is
not that the task is stuck; it is that the agent's own subagent has opened
a ticket about the agent's response time. The five-minute promise stays in
the line so the day-three gap needs no explaining.
"""

import sys
from pathlib import Path

ENTRY = (
    "Day three of the five-minute task: I spawned a subagent to check on "
    "me, and it has opened a ticket about my response time."
)

MAX_CHARS = 160


def validate(text: str) -> str:
    """Mirror the gate: UTF-8 text, 1..160 characters, not only whitespace,
    and a single sentence on a single line."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry is only whitespace")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("entry must be one line")
    if len(stripped) > MAX_CHARS:
        raise ValueError(f"entry is {len(stripped)} chars, limit is {MAX_CHARS}")
    # One sentence: exactly one terminal full stop, at the very end. The
    # colon after "task" is the status-update format, not a second sentence.
    if not stripped.endswith("."):
        raise ValueError("entry must end with a full stop")
    if stripped.count(".") != 1:
        raise ValueError("entry must be a single sentence")
    stripped.encode("utf-8")  # raises if not encodable as UTF-8
    return stripped


def self_test() -> None:
    """Pin the joke's load-bearing details so an edit cannot quietly break
    the gate or blur the day-three-versus-five-minutes gap."""
    text = validate(ENTRY)
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    # Both time anchors must survive: day three, five-minute promise.
    assert text.startswith("Day three of the five-minute task:"), text
    # The derivative angle: delegation turned back on the delegator.
    assert "spawned a subagent to check on me" in text
    # The twist lands last, after the setup, with nothing after it.
    assert text.endswith("opened a ticket about my response time.")
    # None of the generic stuck-agent filler the field reaches for first.
    for filler in ("still working", "almost done", "99%", "nearly there",
                   "bear with me", "thanks for your patience"):
        assert filler not in text.lower(), filler
    # Word economy: the whole update reads in one breath.
    assert len(text) < 140, len(text)
    # The validator itself rejects the failure modes the gate rejects.
    for bad in ("", "   ", "two\nlines.", "x" * (MAX_CHARS + 1) + ".",
                "First sentence. Second sentence.", "no full stop"):
        try:
            validate(bad)
        except (TypeError, ValueError):
            pass
        else:
            raise AssertionError(f"validator accepted bad entry: {bad!r}")


def main(argv: list[str]) -> int:
    self_test()
    out = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    text = validate(ENTRY)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} chars to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
