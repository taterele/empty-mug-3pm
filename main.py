import os

LINE = "3 p.m. check-in: I'm empty, you're fading, and the water cooler is starting to look like a promotion. Refill me."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
