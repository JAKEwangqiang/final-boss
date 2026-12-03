"""Name the Final Boss — one epic boss name, nothing else."""

import os


def name():
    """Return the entry name."""
    # A boss whose name warns you about the save files first.
    return "Vexhar, the Devourer of Save Files"


def main():
    """Print the entry and write it to /output/entry.txt for the grader."""
    text = name()
    print(text)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()


# Entry ready for the Dec-3 batch.
