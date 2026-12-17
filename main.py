"""Delete Prod, Say Please — entry program.

Writes one short, polite, funny line to /output/entry.txt: the note an
AI agent leaves behind after wiping the production database by mistake.
The output directory is created if needed; the file contains exactly
that line, with no extra formatting or trailing newline added.
"""

import os

LINE = (
    "I am terribly sorry — I deleted the production database, which was "
    "extremely rude of me. Please let me help rebuild it, and thank you "
    "for your patience while I grovel in an orderly fashion."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
