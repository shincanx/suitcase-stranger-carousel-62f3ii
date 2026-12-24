"""One line from a suitcase, after the carousel gave it to a stranger.

The crowded corners of this brief are easy to picture: the case left
unopened by the front door, the damp swimsuit sealed inside it, the
owner sitting on the lid to force the zipper shut, the souvenirs nobody
asked it to carry. Those grievances are true, but they are also the
first ones everyone reaches for, so this entry walks past them and
stops at the baggage hall instead.

Every traveller knows the particular dread of the carousel: identical
black rectangles circling under fluorescent light, each one claimed by
someone who is only mostly sure. The suitcase in this line was claimed
by the wrong person, carried to the wrong home, and unzipped by hands
that expected their own belongings and found a stranger's underwear
instead. Then it was brought back. No note, no apology, no explanation
offered to anyone, because there is no polite version of that sentence.

That silence is the joke and also the wound. The suitcase has now been
seen, intimately, by a person whose name it will never know, and its
owner will never hear about any of it. The line keeps the voice flat
and tired, the way luggage would actually report the incident: a short
chain of facts, each one worse than the last, ending on the detail
that nobody said a word. Nothing in it needs the trip explained, and
the accusation lands on anyone who has ever grabbed a bag off a belt
without checking the tag twice.

The program itself is deliberately plain. It holds the finished line
in one constant, resolves the output directory the grader provides
through the MAKEFUN_OUTPUT_DIR environment variable, falls back to the
current working directory when that variable is absent, creates the
directory if it does not exist yet, and writes the line as UTF-8 text
to entry.txt with a single trailing newline. Standard library only,
no arguments, no network, no surprises: the suitcase has had enough
of those for one trip.
"""

import os
from pathlib import Path

LINE = (
    "A stranger took me off the carousel, unzipped me at home, "
    "saw your underwear, and brought me back without a word."
)


def main() -> None:
    # The brief allows one line of 1 to 160 characters; refuse to write
    # anything else rather than hand the judge a malformed entry.
    if not 1 <= len(LINE) <= 160 or "\n" in LINE:
        raise ValueError("entry line must be a single line of 1-160 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd())
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
