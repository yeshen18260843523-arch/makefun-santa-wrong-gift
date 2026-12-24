"""Santa files an official explanation for the gift mix-up."""


sleigh_log = {
    "culprit": "the reindeer union",
    "policy": "every gift get a surprise plot twist this year",
    "result": "your left-handed toaster",
}


def santas_official_excuse(log: dict) -> str:
    return (
        "Sorry, kid — {culprit} insisted {policy}, "
        "so enjoy {result}."
    ).format(**log)


if __name__ == "__main__":
    note_left_by_the_tree = santas_official_excuse(sleigh_log)
    if len(note_left_by_the_tree) > 150:
        raise ValueError("Santa keeps his excuses under 150 characters")
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as stocking:
            stocking.write(note_left_by_the_tree + "\n")
    except OSError:
        pass
    print(note_left_by_the_tree)
