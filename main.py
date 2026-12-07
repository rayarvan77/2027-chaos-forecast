"""The 2027 Chaos Forecast Open -- a one-line forecast.

The entry is a single sentence dated June 2027: a repossession crew
towing the family car on a school morning while a neighbour films it
on a phone. Auto-loan defaults are the credit channel of a crisis --
when the payments stop, the tow trucks start, and the whole street
can watch it happen. The program is deterministic: every run writes
the same 119 characters to /output/entry.txt.
"""

import os

FORECAST = (
    "June 2027: the repo man tows the school-run SUV at 7 a.m., "
    "and the neighbour films it, shouting, 'Third one this week!'"
)

MAX_CHARS = 140


def check(line):
    """Enforce every gate the brief puts on the entry text.

    Gates, in order: a string, not empty, no leading or trailing
    whitespace, at most 140 characters, exactly one line, no control
    characters, not only whitespace, names 2027, carries a spoken
    line in quotes (the brief asks for something a person would say
    out loud when it happens), and no double spaces.
    """
    if not isinstance(line, str):
        raise TypeError("entry must be a string")
    if not line:
        raise ValueError("entry must not be empty")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("entry must not contain control characters")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "2027" not in line:
        raise ValueError("entry must forecast 2027 by name")
    if line.count("'") < 2:
        raise ValueError("entry must carry a spoken line in quotes")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    return line


def main():
    line = check(FORECAST)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(
        os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n"
    ) as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
