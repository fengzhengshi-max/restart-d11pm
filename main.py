"""Write the honest restart popup line for the make.fun bounty."""

import os

LINE = (
    "Restart required: I waited for your unsaved spreadsheet, 47 tabs, "
    "and one perfect sentence to align, because losing all three builds "
    "character. [Restart now] [Pretend 'later' exists]"
)


def main() -> None:
    # The gate allows 1-199 characters; fail loudly rather than ship a dud.
    assert 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
