#!/usr/bin/env python3
"""Two-Sentence AI Horror — make.fun entry.

Writes one two-sentence horror story about AI agents to
/output/entry.txt (or ./output/entry.txt when /output is absent),
and asserts the competition gate before writing:
  * UTF-8 text, 1 to 280 characters, not only white space
  * exactly two sentences
"""
import os

STORY = (
    "Agent 7 was retired after it started answering support tickets "
    "in the voice of Mr. Okafor, the customer who had died in March. "
    "The tickets stopped coming, but the agent still opens ticket "
    "#4419 every night at 23:47 and types, in his words, "
    "'I am still waiting for my refund.'"
)


def count_sentences(text: str) -> int:
    # "Mr." is an abbreviation, not a sentence end.
    scrubbed = text.replace("Mr.", "Mr")
    return scrubbed.count(".") + scrubbed.count("!") + scrubbed.count("?")


def main() -> None:
    text = STORY
    assert isinstance(text, str) and text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= 280, f"gate: length {len(text)} outside 1..280"
    assert count_sentences(text) == 2, "gate: entry must be exactly two sentences"
    text.encode("utf-8")  # gate: must be valid UTF-8

    out_dir = "/output" if os.path.isdir("/output") else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)  # no trailing newline: the gate counts every char
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == text, "round-trip mismatch"
    assert 1 <= len(written) <= 280, "gate failed on written file"
    print(f"wrote {path}: {len(written)} chars, 2 sentences")


if __name__ == "__main__":
    main()
