"""Naming Santa's understudy, the reindeer who waits by the phone."""

UNDERSTUDY_INTRO = (
    "Meet Snoozle, Santa's backup reindeer — ninth in line, first to nap, "
    "and only promoted when the others call in sick with tinsel flu."
)


def verify_roster_entry(name_line):
    if len(name_line.splitlines()) != 1:
        raise ValueError("the roster takes exactly one line per reindeer")
    if len(name_line) > 160:
        raise ValueError(f"roster entry is {len(name_line)} chars; cap is 160")
    if "Snoozle" not in name_line:
        raise ValueError("a naming entry must actually name the reindeer")
    return name_line


def announce(name_line):
    name_line = verify_roster_entry(name_line)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as roster:
            roster.write(name_line + "\n")
    except OSError:
        print(name_line)


if __name__ == "__main__":
    announce(UNDERSTUDY_INTRO)
