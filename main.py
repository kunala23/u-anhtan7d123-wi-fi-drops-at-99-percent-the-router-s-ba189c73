"""Writes the router's one-line excuse for dropping at 99 percent.

Deterministic, standard library only, no network access. The line is
at most 180 characters, printed to stdout and, when MAKEFUN_OUTPUT_DIR
is set, also written to output.txt inside that directory.
"""

import os

LINE = (
    "At 99% I remembered the last 1% was in my other router, so for "
    "safety reasons we will both have to start again from the beginning."
)

assert len(LINE) <= 180


def main() -> None:
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "output.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
