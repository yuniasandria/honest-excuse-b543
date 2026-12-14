"""The Honest Excuse entry: writes one excuse line to the output file."""

import os

LINE = (
    "I set 14 reminders this week and snoozed every one like I was "
    "delegating to a braver colleague. He is also me. He starts now "
    "\u2014 done by noon."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280 and LINE.strip(), "line must fit the 1-280 gate"
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
