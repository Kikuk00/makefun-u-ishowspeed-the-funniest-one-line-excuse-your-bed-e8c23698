import os

LINE = (
    "You hit snooze at 6:40 on a Monday, so I took it as a legally binding contract. "
    "The blanket hit burrito temperature, your left foot finally thawed, "
    "and the pillow has already filed for custody."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
