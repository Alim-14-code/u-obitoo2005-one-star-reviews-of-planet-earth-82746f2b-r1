"""One-Star Reviews of Planet Earth — R1 entry.

Writes a single-line 1-star review of Planet Earth to /output/entry.txt.
Gate: 1-159 UTF-8 characters, not only whitespace.
"""

import os


def entry_text() -> str:
    """The review line. One sentence, one complaint, one landlord."""
    return "One star. Advertised as a blue planet, arrived mostly beige, and the landlord keeps turning the heating up without asking."


def main() -> None:
    text = entry_text()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text.encode("utf-8")) <= 159, "entry must be 1-159 UTF-8 characters"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
