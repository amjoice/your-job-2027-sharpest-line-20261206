"""Your Job in 2027: The Sharpest Line entry.

Writes one line (a single sentence, at most 140 characters) about
what AI does to a radiologist by 2027, to /output/entry.txt.
"""

import os

LINE = (
    "By 2027 the radiologist just signs the AI's report, adds "
    "'clinical correlation recommended,' and gives the lawsuit "
    "a human name."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
