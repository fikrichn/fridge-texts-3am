"""The fridge texts at 3am, in one line.

After three hopeful visits for the same leftover cake, the fridge
finally sets a boundary and starts charging rent for the fourth.
"""

ENTRY = (
    "We need to talk about the leftover cake: you've opened me three "
    "times tonight, and the fourth visit costs rent."
)
MAX_CHARS = 160


def main() -> None:
    """Print the entry and save it where the bounty runner expects it."""
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, over {MAX_CHARS}"
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        # Local runs may not have an /output directory; printing is enough.
        pass


if __name__ == "__main__":
    main()
