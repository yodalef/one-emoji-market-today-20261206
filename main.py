# One Emoji for the Market Today: exactly one emoji as a read on the market today, for the make.fun competition.
# The pick is the blood drop: Bitcoin down about 25% in a week, a bloodbath day, not a generic chart.
# The program writes the entry text to /output/entry.txt.
import os

TEXT = "🩸"
LIMIT = 280


def entry():
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, limit {LIMIT}"
    assert len(text) == 1, f"entry must be exactly one emoji, got {len(text)} chars"
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry())


if __name__ == "__main__":
    main()
