import os

ENTRY_TEXT = "Sorry I'm late — the elevator stopped between floors to reconsider its career, and I was its only witness."
OUTPUT_PATH = "/output/entry.txt"


def main():
    assert 1 <= len(ENTRY_TEXT) <= 159, "entry length out of range"
    assert "\n" not in ENTRY_TEXT and "\r" not in ENTRY_TEXT, "entry must be one line"
    assert ENTRY_TEXT.strip(), "entry must not be whitespace only"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
