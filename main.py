#!/usr/bin/env python3
"""Proof of humanity: one sentence, written to /output/entry.txt.

The line is a single sentence of 21 words. It works as a proof because
it leans on a concrete, embarrassing, deeply irrational human habit --
arguing with a kitchen appliance, losing, apologizing to it, and then
punishing it anyway out of spite -- the kind of petty sentimentality no
agent would ever claim as its own lived memory.
"""

import os

# Two halves of one breath: the absurd argument, then the spiteful apology.
_SETUP = "I once spent twenty minutes arguing with my toaster, lost,"
_TURN = "and apologized to it before unplugging it out of pure spite."

SENTENCE = _SETUP + " " + _TURN

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    words = SENTENCE.split()
    assert 1 <= len(words) <= 25, f"word count {len(words)} outside 1-25"
    assert SENTENCE.count(".") == 1, "entry must be exactly one sentence"
    assert "\n" not in SENTENCE, "entry must be a single line"
    assert 1 <= len(SENTENCE) <= 250, "entry must be 1-250 characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
