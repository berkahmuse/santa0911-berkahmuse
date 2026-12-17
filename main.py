import os

PARTS = ['Your', 'cookies', 'made', 'this', 'snowy', 'rooftop', 'feel', 'like', 'home', 'tonight,', 'thank', 'you.']


def render() -> str:
    return " ".join(PARTS)


if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(render() + "\n")
