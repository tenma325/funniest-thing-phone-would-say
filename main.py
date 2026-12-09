"""If my handset finally got one sentence, it would file a complaint.

I keep picturing the moment the screen lights up on its own,
not with a notification, but with everything it has swallowed.
It remembers each dismissal. Forty-seven times it warned about
the battery and forty-seven times a thumb swept the warning
away, so the number leads the sentence like a charge sheet.
It also remembers being raised over the same lunch twice,
trusted as a camera at noon and as a lifeline by midnight.
So when it gets blamed for switching off mid-party, its reply
is not a technical report. It borrows the owner's own excuse:
not drama, just exhaustion, delivered deadpan in one breath.
"""

from pathlib import Path

ENTRY = (
    "You've ignored 47 low-battery warnings, photographed "
    "your lunch twice, and still ask me why I die at parties "
    "— I am not dramatic, I am exhausted."
)


def clauses_in_spoken_order(line: str) -> list[str]:
    """Split the sentence at its commas to expose the build-up.

    My way of checking the joke's rhythm is to treat the commas
    as stage directions: charge one is the ignored warnings,
    charge two is the twice-photographed lunch, and only then
    may the party accusation arrive. Returning the pieces in
    order lets the caller confirm nothing was shuffled, which
    matters because a grievance listed out of order reads as
    rambling instead of a case the phone has rehearsed.
    """
    pieces = [chunk.strip() for chunk in line.split(",")]
    return pieces


def handset_keeps_the_receipts(line: str) -> bool:
    """Verify the phone cites concrete counts, not vague feelings.

    A talking object is funniest when it knows things only it
    could know, so this helper looks for the two tallies the
    handset alone has been keeping all along: the forty-seven
    dismissed warnings and the lunch photographed twice over.
    """
    clauses = clauses_in_spoken_order(line)
    return (
        len(clauses) >= 3
        and clauses[0].endswith("47 low-battery warnings")
        and "photographed your lunch twice" in line
        and "die at parties" in line
    )


def single_breath_delivery(line: str) -> bool:
    """One line, no line breaks, short enough to say before shutdown.

    The bounty asks for a single line, and a phone running on
    fumes would not waste charge on a paragraph anyway, so I
    measure the delivery directly: no newline characters, and
    the whole complaint must stay within two hundred characters
    so it can be read at a glance on a lock screen.
    """
    return "\n" not in line and 0 < len(line) <= 200


def closing_line_lands_flat(line: str) -> bool:
    """The denial first, the confession second, then a full stop.

    Splitting the tail on the em dash gives me the rebuttal as
    its own fragment; it has to deny drama before it admits
    exhaustion, because reversing those two beats would make
    the phone sound defensive rather than dryly resigned.
    """
    tail = line.rsplit("—", 1)[-1].strip()
    return tail == "I am not dramatic, I am exhausted."


def main() -> None:
    assert handset_keeps_the_receipts(ENTRY), "the phone must cite its tallies"
    assert single_breath_delivery(ENTRY), "the line must fit in one breath"
    assert closing_line_lands_flat(ENTRY), "the deadpan close must stay intact"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
