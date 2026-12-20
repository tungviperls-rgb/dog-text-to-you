"""The Funniest Text Your Dog Would Send You — make.fun entry.

Writes one line (at most 160 characters) to entry.txt inside
MAKEFUN_OUTPUT_DIR (the grader sets it to /output). Without that
variable, falls back to ./output/entry.txt and echoes to stdout.
"""

import os

TEXT = (
    "you stole my warm couch spot while i got water, so i sat on your "
    "laptop. your email to your boss just says 'asdfghjkl.' honestly, "
    "he needed to hear it."
)


def main() -> None:
    # Gate guard: the sealed scorer accepts only 1-160 characters on one
    # line, so refuse to write anything that could score invalid.
    assert 1 <= len(TEXT) <= 160, f"entry is {len(TEXT)} characters"
    assert "\n" not in TEXT, "entry must be a single line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.getcwd(), "output"
    )
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
