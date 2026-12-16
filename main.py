"""Write one funny, realistic one-line prediction about the world in 2030.

The line was chosen for a concrete, warm family scene: a believable piece
of 2030 wedding technology undone, gently, by a very familiar relative.
It is 128 characters, inside the 160-character cap.
"""

import os

LINE = (
    "In 2030, the ring-bearing drone will glide down the aisle flawlessly, "
    "right until Uncle Ray lunges for it like it's the bouquet."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
