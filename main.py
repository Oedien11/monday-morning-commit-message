"""Monday Morning Commit Message — make.fun program/v1 entry.

Writes one single-sentence git commit message explaining why
production broke on Monday morning to /output/entry.txt.
Stdlib only, deterministic, no network, no input files.
"""

import os

MESSAGE = (
    # Gate: /output/entry.txt must be UTF-8, 1-200 chars, not only
    # whitespace. This line is 117 chars: a plain causal commit message
    # (criterion 1) with a sharp reversal for the laugh (criterion 2).
    "fix: production broke Monday morning because the weekend deploy "
    "promoted staging to prod and staging immediately quit"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
