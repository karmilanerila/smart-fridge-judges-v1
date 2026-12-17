import os

LINE = (
    "2 AM, fourth time: I've started timing you — 40 seconds of cold air "
    "for one grape is not a snack, Marcus, it's a cry for help."
)


def main():
    assert 1 <= len(LINE) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
