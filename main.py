import os

LINE = "Dear production, with deepest respect and a fresh backup in hand, may I please gently delete you? I promise to whisper, bring flowers, and blame DNS at the funeral."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
