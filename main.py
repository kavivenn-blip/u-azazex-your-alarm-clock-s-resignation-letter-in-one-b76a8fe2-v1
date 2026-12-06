#!/usr/bin/env python3
"""Write one line -- an alarm clock's resignation letter -- to /output/entry.txt.

Entry for make.fun bounty u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2:
"Your Alarm Clock's Resignation Letter, In One Line".
The text is a single line of at most 199 characters (Unicode code points),
written deterministically with no network access and no dependencies beyond
the Python standard library. The line was chosen by a 5-way round-robin
tournament plus a top-up against its runner-up, then replaced the previous
finalist after winning its reformulation test 2-0 (see the build notes).
"""

import os

TEXT = "My notice is two weeks, my patience is none. I rang 6 a.m. 214 times; you rose for 3, and each miss is on your record. Final ring Friday; the kettle takes over."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
