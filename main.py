"""Worst sentence in a code review — make.fun entry program.

Writes a single sentence to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

The entry is a reviewer's confession in one breath: a 4,000-line diff,
a description lying about it, then the surrender of having approved
without reading past file three.

Draft record (pass 1): "The test is called
`test_it_works_for_real_this_time` and it still fails."
"""

import os

ENTRY = "Your PR is 4,000 lines, the description says 'minor cleanup', and I approved it anyway because I stopped reading at file three."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
