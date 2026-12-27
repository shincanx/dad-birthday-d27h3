"""Thirty Years Younger - one-line excuse for forgetting a password again.

Most entries in this bounty cluster around the same familiar props: the
sticky note that fell off the monitor, the password manager locked behind
its own master password, the cat walking across the keyboard, or a phone
that died at exactly the wrong moment. Those are funny, but they are also
the first three jokes everyone reaches for, so this entry deliberately
avoids all of them.

Instead, the believable personal detail here is a family one: a father
who has been quietly shaving thirty years off his age at every birthday
for as long as anyone can remember. The password was built from that
birthday, so for years the login screen happily accepted the fictional
year - the year that kept him thirty years younger on paper, on forms,
and apparently on this account too.

The twist lands at the end: today, for once, the real year was typed.
Not the party year, not the year on the cake, but the actual year - and
of course that is the one version the account has never seen. The excuse
works because it is not really about forgetting; it is about finally
remembering the truth at exactly the wrong moment, and being locked out
by honesty rather than by a bad memory.

That gives the line a small story in a single sentence: a dad, a
birthday, a thirty-year lie, and a login screen that preferred the lie.
It stays well under the 140-character limit, needs no props, and the
personal detail is specific enough to feel true without explaining
itself to death.

Revision note: tightened the wording so the punchline - typing the real
year after thirty years of the fictional one - arrives as the very last
beat of the sentence, with nothing after it to soften the joke. The
setup stays in plain, everyday language so the final twist reads like a
confession rather than a setup-punchline routine, which suits an excuse
you would actually type to a support desk or a friend.
"""

import os
from pathlib import Path

LINE = "It was my dad's birthday, but he lied about his age for thirty years, so I finally typed the real year."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
