# One system-prompt line for coding agents, emitted for the make.fun harness.
# The line closes the reproduce-then-verify loop agents most often skip:
# prove the bug exists first, then prove the fix with the same command.
import os

SENTENCE = (
    "Before fixing a bug, run one command that makes it fail; after the fix, "
    "rerun that command and the closest related test, and quote both results "
    "before saying done."
)


def emit() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(SENTENCE)
    except OSError:
        pass
    print(SENTENCE)


if __name__ == "__main__":
    emit()
