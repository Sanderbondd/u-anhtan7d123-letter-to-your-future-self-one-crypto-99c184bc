#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Writes a short letter to the writer's future self about one crypto
lesson worth remembering, to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set). Python 3 standard library only.
"""

import os

LETTER = """Dear future me,

Remember the night the market dropped, you refreshed the price each
minute, then sold everything at the bottom — and woke to it
recovering without you. It cost a month's savings and a week of
sleep.

The lesson isn't that prices fall. It's that you decided at 3 a.m.,
tired and scared, and called that thinking.

Now I decide when I'm calm and write it down. If you're reading this
at 3 a.m. with your thumb on the sell button — put the phone down.
Sleep first.

Love, past you"""


def main() -> None:
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 500
    # characters, not only white space.
    assert 1 <= len(LETTER) <= 500, f"letter is {len(LETTER)} chars"
    assert LETTER.strip(), "letter must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LETTER)
    print(f"Wrote {len(LETTER)} characters to {path}")


if __name__ == "__main__":
    main()
