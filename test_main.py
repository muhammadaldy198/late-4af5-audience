# SPDX-License-Identifier: MIT
"""Check that the emitted excuse obeys the gate."""

from pathlib import Path

source = Path(__file__).parent / "main.py"
text = source.read_text(encoding="utf-8")
assert "applauded my own introduction" in text, "final pivot missing"
assert "turnstile" not in text and "coffee" not in text, "redo5 mechanism leaked in"
assert "Sorry I'm late" in text, "excuse opener missing"
line = text.split('EXCUSE = "')[1].split('"')[0]
assert 1 <= len(line) <= 200 and line.strip(), "gate length failed"
assert line.endswith("introduction"), "reveal must close the line"
print(f"gate ok: {len(line)} chars")
