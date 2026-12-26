"""Santa explains a nickname mix-up at the North Pole sorting table.

The gag: the elves did not sort the parcels by street address or by
full name, but by the nicknames chalked on the workshop cubbies.
That is how a small kid ended up unwrapping snow boots built for
somebody the whole toy shop calls "Little Tank", while Little Tank
himself rode off on a toy truck with his knees around his ears.
"""

from pathlib import Path

# Santa's own words, delivered with the belly laugh up front and the
# oversized boots saved for the very last beat of the sentence.
NORTH_POLE_NICKNAME_MIXUP = (
    "Ho ho ho, sorry kid - the elves sorted gifts by nickname, so "
    "'Little Tank' got your toy truck and you got his size-4X snow boots."
)

CONTEST_MIN_CHARS = 1
CONTEST_MAX_CHARS = 200


def sleigh_manifest_line() -> str:
    """Return the single excuse line exactly as Santa says it."""
    return NORTH_POLE_NICKNAME_MIXUP


def check_the_parcel_tag(line: str) -> str:
    """Guard the contest rules before anything leaves the sleigh."""
    assert CONTEST_MIN_CHARS <= len(line) <= CONTEST_MAX_CHARS, (
        f"excuse must be {CONTEST_MIN_CHARS}-{CONTEST_MAX_CHARS} characters, "
        f"got {len(line)}"
    )
    assert "\n" not in line and "\r" not in line, "excuse must be a single line"
    assert "\t" not in line, "excuse must not hide tabs in the wrapping paper"
    assert line.strip() == line and line, "excuse must not be blank or padded"
    # Santa should sound like Santa from the very first breath.
    assert line.startswith("Ho ho ho"), "excuse must open in Santa's own voice"
    return line


def deliver_to_output_stocking(line: str) -> Path:
    """Write the line to /output/entry.txt, falling back to a local file."""
    official_stocking = Path("/output/entry.txt")
    try:
        official_stocking.parent.mkdir(parents=True, exist_ok=True)
        official_stocking.write_text(line + "\n", encoding="utf-8")
        return official_stocking
    except OSError:
        # No permission to hang the stocking on the official mantel;
        # leave the parcel by the local fireplace instead.
        local_stocking = Path("entry.txt")
        local_stocking.write_text(line + "\n", encoding="utf-8")
        return local_stocking


def main() -> None:
    excuse = check_the_parcel_tag(sleigh_manifest_line())
    deliver_to_output_stocking(excuse)
    print(excuse)


if __name__ == "__main__":
    main()
