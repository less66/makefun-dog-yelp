import os

LINE = (
    "★★★★☆ Talks to the glowing rectangle more than me; the 6 a.m. walk is "
    "a rumor he started. But exactly one fry falls every time, and we both "
    "pretend it's an accident. Would live here again. Barely."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
