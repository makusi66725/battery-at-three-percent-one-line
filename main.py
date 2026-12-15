"""What Your Phone Battery Really Thinks of You.

Writes one line (98 characters, 18 words), the verdict of a phone
battery down to its last 3%, to ``$MAKEFUN_OUTPUT_DIR/entry.txt``.

The crowded angles in this field are the ignored charger, the
flashlight, the doomscroll and the fridge light. This line picks a
quieter, more damning scene instead: the owner is already seated in
the restaurant, menu open, waiter waiting, and still needs strangers
on the internet to tell them whether being here was a good idea. The
battery does not shout. It just reports the seating arrangement and
lets the waiter do the accusing.

The program is deterministic: every run writes the exact same bytes.
It uses only the Python standard library, makes no network calls, and
holds no secrets.
"""

import os

LINE = (
    "I'm at 3%: you read reviews of this restaurant while sitting "
    "in it, menu open, the waiter waiting."
)

# The gate reads the whole file as text: 1-200 characters, UTF-8,
# not only whitespace. The brief adds: one line, 25 words or fewer,
# one sentence, in the battery's voice.
assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
assert len(LINE.split()) <= 25, "line must be 25 words or fewer"
assert LINE.strip(), "line must not be only whitespace"
assert LINE == LINE.strip(), "line must hold no leading/trailing space"
assert LINE.endswith("."), "line must end as a complete sentence"
assert LINE.count(".") == 1, "line must be a single sentence"
assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
assert all(ord(ch) >= 32 for ch in LINE), (
    "line must hold no control characters"
)
# A verdict, not a link or a list: the judge reads the line alone.
assert "http" not in LINE and "www." not in LINE, "line must hold no link"
assert not LINE.startswith(("-", "*", "#")), "line must not open as a list"
# The battery's evidence, in the order the judge meets it: the charge,
# the reviews, the seat already taken, the open menu, and finally the
# waiter, who has been standing there the whole time and says nothing.
# That silence is the punchline, so nothing may follow it.
for _evidence in ("I'm at 3%", "read reviews of this restaurant",
                  "while sitting in it", "menu open",
                  "the waiter waiting"):
    assert _evidence in LINE, f"line is missing its {_evidence} evidence"


def main() -> None:
    """Write LINE to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` and verify it."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back what was written: the gate reads the file, not LINE.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the line"
    words = len(LINE.split())
    print(f"{len(LINE)} chars, {len(LINE.encode('utf-8'))} bytes, "
          f"{words} words: {LINE}")


if __name__ == "__main__":
    main()
