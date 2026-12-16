#!/usr/bin/env python3
"""The Printer's Defence — make.fun entry.

Writes the office printer's own one-line excuse (at most 200
characters, first person, family-friendly, no brands or links) to
/output/entry.txt, as the competition requires. The output directory
can be overridden with MAKEFUN_OUTPUT_DIR for local testing; the
grader's /output is the default.

The line: months of neglect, then a demand for 40 copies in five
minutes. The printer panics — and "ate page two" lands the excuse as
a fresh, instantly pictured image on the final words.
"""

import os

LINE = (
    "You ignored me for months, then demanded 40 copies in five "
    "minutes, so I panicked and ate page two."
)


def main() -> None:
    # Gate and brief checks, mirrored locally so a bad edit fails
    # before submission: one line, first person, five-minute demand,
    # no links, inside the 1-200 character gate.
    assert "\n" not in LINE, "entry must be one line"
    assert LINE.startswith("You ignored me"), "printer speaks first"
    assert "five minutes" in LINE, "brief: five minutes to deadline"
    assert "I panicked" in LINE, "first-person excuse"
    assert "http" not in LINE and "www." not in LINE, "no links"
    assert LINE.endswith("ate page two."), "punchline lands last"
    assert LINE.strip(), "entry must not be only whitespace"
    assert 1 <= len(LINE) <= 200, "entry outside 1-200 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
