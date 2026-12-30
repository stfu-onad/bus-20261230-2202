import os

SENTENCE = (
    "Sorry, I saw you waving at your stop, but the 42 behind me has been "
    "riding my bumper since the depot like it wants my route, and I was "
    "not braking first and giving it the satisfaction."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
