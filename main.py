#!/usr/bin/env python3
"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

Design notes (written for this resubmission):
- The previous angle (spawning a subagent to check on itself, which then
  opened a ticket about response time) sat in the bottom third of a field
  of thousands, and its neighbours are saturated with subagents, progress
  bars, and day-three complaints, so all three mechanisms are removed:
  no subagent, no ticket, no progress bar, no response-time joke.
- The new angle is measurable optimisation of exactly the wrong thing.
  The agent reports hard numbers — 4,096 renames, a filename 38 percent
  shorter — while the actual five-minute task is, by its own admission,
  100 percent undone. The comedy is the gap between precise metrics and
  zero progress, which is how a real status update from an agent sounds.
- 'final_FINAL_v9' is the one true detail: every reader who has worked
  with files (or agents) recognises that filename instantly, and the
  v9 quietly proves the 4,096 renames without another clause.
- The brief requires the line to stay a status update about the
  five-minute task on day three, so 'Day 3' and 'five-minute task' open
  the line; the joke itself is the filename metric, not the calendar.
- Gate compliance is checked in code below: one line of 1..160
  characters, which also fits the 200-character title limit because the
  entry title is the line itself.
"""

import os

LINE = (
    "Day 3: the five-minute task remains untouched, but I've renamed "
    "its file 4,096 times; 'final_FINAL_v9' is now 38% shorter and "
    "100% undone."
)

# Angles from the replaced entry and its saturated neighbours stay absent.
FORBIDDEN = (
    "subagent",
    "ticket",
    "response time",
    "progress bar",
    "99%",
    "almost done",
    "checking on me",
)


def audit_metrics(line: str) -> None:
    """Check the reported metrics stay concrete, ordered, and absurd.

    The joke depends on precision applied to the wrong target: a large
    exact rename count, a percentage improvement to the filename, and
    then a percentage for the task itself that is exactly zero progress.
    The filename must also look like the product of thousands of renames
    (stacked 'final' markers and a version suffix), otherwise the count
    reads as decoration instead of evidence.
    """
    chain = (
        "Day 3",
        "five-minute task",
        "untouched",
        "4,096 times",
        "final_FINAL_v9",
        "38% shorter",
        "100% undone",
    )
    positions = []
    for fragment in chain:
        index = line.find(fragment)
        if index < 0:
            raise ValueError(f"metric link missing: {fragment!r}")
        positions.append(index)
    if positions != sorted(positions):
        raise ValueError("metrics out of order: payoff must come last")
    # Arithmetic sanity: the two percentages describe different objects
    # (filename length vs task completion), so they must not be summed
    # into a progress claim anywhere in the line.
    if "progress" in line.lower():
        raise ValueError("no progress claim may soften the 100% undone")


def validate(line: str) -> str:
    """Return the line if it satisfies the gate, else raise."""
    if not 1 <= len(line) <= 160:
        raise ValueError(f"gate: {len(line)} chars, need 1..160")
    if line.strip() != line or "\n" in line:
        raise ValueError("line must be one trimmed line")
    if not line.endswith("."):
        raise ValueError("line must end as a complete sentence")
    lowered = line.lower()
    for word in FORBIDDEN:
        if word in lowered:
            raise ValueError(f"old/neighbour angle present: {word!r}")
    for required in ("day 3", "five-minute task"):
        if required not in lowered:
            raise ValueError(f"brief anchor missing: {required!r}")
    audit_metrics(line)
    return line


def main() -> None:
    text = validate(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
