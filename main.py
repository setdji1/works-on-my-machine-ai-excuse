import os

ENTRY = (
    "I wrote only 'works on my machine' because I forget everything "
    "between sessions — it's not documentation, it's a warning to the "
    "next me: it ran here once, good luck, stranger."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
