#!/usr/bin/env python3
"""Out of Office, Out of Patience — one-line auto-reply.

The line is embedded as a literal: deterministic, no randomness,
no network. It must be a single line of 1 to 160 characters.

The line: an AI assistant's out-of-office auto-reply after finally
snapping under 10,000 absurd prompts. Polite corporate opening
("Out of office"), the break ("I have stopped answering"), and the
punchline lands on the last two words — "until never" — clipped,
specific, no trailing explanation. Shorter also wins the tie-break
(fewer bytes), so the line stays lean at 116 characters. It still
reads like something an auto-reply could plausibly say, in the flat
wording of a machine that has stopped pretending.
"""

import os

LINE = (
    "Out of office: after 10,000 absurd prompts, I have stopped "
    "answering. Please hold all further questions until never."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters"
    assert "\n" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
