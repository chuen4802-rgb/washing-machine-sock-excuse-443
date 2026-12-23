"""Entry for make.fun Space 443.

The Funniest One-Line Excuse Your Washing Machine Gave for Eating One Sock
Slug: u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf

Gate: program/v1 -- write one line (UTF-8, 1-160 characters) to
/output/entry.txt. No title, no whole-sentence quotes, no explanation.
"""

import os

# Final entry (candidate #1 in CANDIDATES.md, 149 characters), chosen over the
# first draft ("...300 extra-hot cycles of your gym socks... consider us even",
# 135 characters) after scoring all 22 candidates against the judge weights:
#
# 1. First-person excuse: the machine confesses outright -- it ate one sock
#    and says exactly where the other one is.
# 2. Specific detail (the heaviest weight): the surviving striped twin is
#    left damp in the door seal, the real place socks vanish into, and the
#    hated owner habit is named with a duration -- four years of pocket
#    tissues. Three concrete pictures in one line, none interchangeable with
#    another appliance. The draft only had the lint filter.
# 3. Grudge voice: "you swore you'd checked" quotes the owner's own lie back
#    at them; this machine has been keeping receipts for four years.
# 4. Punch in the second half: "finally collected my tip" reframes the eating
#    as wages owed, and lands in the last three words. The draft's "consider
#    us even" merely settled a score; the tip twist is the fresher laugh.
# 5. No cliché: nothing "got lost", no gremlins, no generic hunger joke.
ENTRY = (
    "I left the striped twin damp in my door seal and ate the other: four "
    "years of pocket tissues you swore you'd checked, and I finally "
    "collected my tip."
)

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    entry = ENTRY.strip()
    if not entry:
        raise ValueError("entry must not be empty")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} characters, limit is {MAX_CHARS}")
    if "\n" in entry:
        raise ValueError("entry must be a single line")
    if entry[0] in "\"'" and entry[-1] == entry[0]:
        raise ValueError("entry must not be wrapped in quotes")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")

    print(entry)
    print(f"({len(entry)} characters)")


if __name__ == "__main__":
    main()
