# SPDX-License-Identifier: MIT
import os

# One line, spoken by the plant. The care went to the plastic fern twice,
# with an apology once; correcting the owner is what has been given up.
LINE = (
    "You watered the plastic fern twice this month "
    "and apologized to it once. I've stopped correcting you."
)


def main():
    # Gate: UTF-8 text, one line, 1-160 characters, not only white space.
    assert 1 <= len(LINE) <= 160
    assert LINE.strip() == LINE
    assert "\n" not in LINE and "\r" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
