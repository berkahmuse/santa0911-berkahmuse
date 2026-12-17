"""Santa leaves a twelve-word note by the empty cookie plate.

Warmth first: the snowy rooftop felt like home tonight.
"""
import os

WORDS = [
    "Your", "cookies", "made", "this", "snowy", "rooftop",
    "feel", "like", "home", "tonight,", "thank", "you.",
]


def render() -> str:
    return " ".join(WORDS)


if __name__ == "__main__":
    text = render()
    assert len(WORDS) == 12, "note must be exactly 12 words"
    assert 1 <= len(text) + 1 <= 200, "outside gate 1-200"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
