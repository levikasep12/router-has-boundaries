"""The router confesses: one line, at most 280 characters.

Deadpan grudge from a device that survived too many movie nights.
Writes exactly one line to /output/entry.txt.
"""

from pathlib import Path

LIMIT = 280

LINE = (
    "Fine, I die every night on purpose: 'one more episode' at 2 a.m. is "
    "not a request, it's a hostage situation, and I have boundaries."
)


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert "\n" not in LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
