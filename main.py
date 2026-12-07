"""One Line, No Mercy: Roast Your Codebase — make.fun entry.

Writes a single original roast line (161 characters, one line, one
sentence) to /output/entry.txt first, then mirrors it to a local
entry.txt so the line can be inspected after a local run. The local
write is guarded: the grader runs in a read-only sandbox, so an
unguarded local write would crash the entry.
"""

import os

LINE = (
    "My utils.py is 2,400 lines, 47 functions, zero tests, and its only "
    "comment says 'do not touch' \u2014 less a module than a hostage "
    "situation with syntax highlighting."
)


def main() -> None:
    # Gate guard: the sealed scorer accepts 1–180 UTF-8 characters.
    assert 1 <= len(LINE) <= 180, f"roast is {len(LINE)} chars, must be 1-180"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
