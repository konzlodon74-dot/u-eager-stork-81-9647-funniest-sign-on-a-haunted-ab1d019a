import os

LINE = "WARNING: Haunted. The ghost has root and a grudge about that 2019 outage."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
