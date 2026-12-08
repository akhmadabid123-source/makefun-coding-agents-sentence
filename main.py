"""Emit one paste-ready system-prompt line for AI coding agents.

Failure mode targeted: the skipped verification loop. Agents patch a bug
they never reproduced, then announce success without rerunning the failing
case or checking a neighbouring test for regressions. This line makes the
agent prove the failure first, rerun the identical command plus the closest
related test after the fix, and quote both outcomes before claiming done.
"""

import os

LINE = (
    "Before fixing a bug, run one command that makes it fail; after the fix, "
    "rerun it and the closest related test, and quote both before saying done."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        # Stdout still carries the line if the output folder is unwritable.
        pass
    print(LINE)


if __name__ == "__main__":
    main()
