"""Your Session Has Expired: The One-Line Version That Hurts — make.fun entry.

Writes one expired-session notice (one line, <=199 chars) to /output/entry.txt.
Deterministic, stdlib only, no network, no randomness, no time, no env reads
except an optional ENTRY_OUTPUT override used only for local testing.
The grading sandbox runs this program and gates /output/entry.txt.
"""

import os

LINE = "Mail timed out. Sign in to resume your carefully worded apology at Dear."


def main():
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # No trailing newline: the file must be exactly the line, 1-199 chars.
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
