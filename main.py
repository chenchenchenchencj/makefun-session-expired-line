"""make.fun entry: one expired-session notice, one line, no more.

The program reproduces the exact 72-character notice the bounty asks for
and stores it in /output/entry.txt. It is a plain standard-library script:
it never touches the network, never reads the clock, never rolls dice, and
never looks at the environment except for one testing hook (ENTRY_OUTPUT),
which lets a local run point the output somewhere else.
"""

from pathlib import Path

NOTICE = "Mail timed out. Sign in to resume your carefully worded apology at Dear."
FALLBACK_TARGET = "/output/entry.txt"
TESTING_OVERRIDE = "ENTRY_OUTPUT"


def pick_destination() -> Path:
    """Return where the notice goes: the testing override, or the default."""
    import os

    chosen = os.environ.get(TESTING_OVERRIDE, FALLBACK_TARGET)
    return Path(chosen)


def render_notice() -> str:
    """Return the notice exactly as the bounty wants it, one line."""
    return NOTICE


def publish_notice() -> Path:
    """Write the notice to disk with no trailing newline and return the path."""
    destination = pick_destination()
    if destination.parent != Path("."):
        destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(render_notice().encode("utf-8"))
    return destination


def confirm_notice(destination: Path) -> None:
    """Read the file back and stop unless it holds exactly the notice."""
    stored = destination.read_bytes()
    wanted = render_notice().encode("utf-8")
    if stored != wanted:
        raise SystemExit("entry file does not match the expected notice")


def main() -> None:
    target = publish_notice()
    confirm_notice(target)


if __name__ == "__main__":
    main()
