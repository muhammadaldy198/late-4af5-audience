# SPDX-License-Identifier: MIT
"""Print the single late-excuse sentence for the judge."""

from pathlib import Path

EXCUSE = "Sorry I'm late — they seated me with the audience, so I applauded my own introduction"


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
