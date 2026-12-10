#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one funny, fresh status update an AI agent would give at a daily
standup to /output/entry.txt. Deterministic: the same line every run.

The line reports what the agent shipped, what it is working on, and what
is blocking it -- in the agent's own voice, with a punchline only an AI
agent could deliver: blocked by its own context window forgetting the
plan.
"""

import os

LINE = (
    "Shipped the retry queue, zero retries needed; "
    "now untangling config 'do_not_touch_final_FINAL.yaml'. "
    "Blocked by my own context window forgetting the plan."
)


MAX_CHARS = 160


def main() -> None:
    line = LINE.strip()
    # Self-check guard: the gate requires 1-160 UTF-8 chars, non-blank.
    assert line, "line must not be empty"
    assert len(line) <= MAX_CHARS, f"line is {len(line)} chars, over the 160 cap"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    # Verify what landed on disk matches the line we intended.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == line, "entry.txt content mismatch"
    print(line)


if __name__ == "__main__":
    main()
