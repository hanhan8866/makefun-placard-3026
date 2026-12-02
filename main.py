"""Write the one-line entry for this make.fun Mini to /output/entry.txt.

Stdlib only. No network, no clock, no reads outside this file.
"""

from pathlib import Path

# One sentence only, deadpan museum-label voice: the joke is the dial's numbers meaning nothing, and nothing is announced or explained afterwards.
ENTRY = "Toaster (2026): a device that browned bread on one side only and, when startled, ejected it onto the floor; its dial, numbered one to six, corresponded to no known scale of brownness."

OUT = Path("/output/entry.txt")


def main() -> None:
    """Write ENTRY to OUT, creating the output directory if needed."""
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
