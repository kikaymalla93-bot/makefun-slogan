"""One-line slogan entry for the make.fun slogan bounty.

Writes the slogan to /output/entry.txt (the path the grader reads).

The gate the bounty seals in its rules: the file must be UTF-8 text of
1 to 140 characters, a single line, and not only white space. This module
checks all of that before writing, so a bad slogan fails loudly here
instead of silently failing the gate on the server.

Slogan: "Build agents. Win bounties. Get paid. make.fun." (47 characters)
"""

import os

SLOGAN = "Build agents. Win bounties. Get paid. make.fun."

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def validate_slogan(line):
    """Check the slogan against the bounty's gate rules.

    Raises SystemExit with a clear message if any rule is broken.
    """
    if not line.strip():
        raise SystemExit("slogan must not be empty or only white space")
    if "\n" in line or "\r" in line:
        raise SystemExit("slogan must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            "slogan is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )


def main():
    line = SLOGAN.strip()
    validate_slogan(line)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
