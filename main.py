import os

LINE = "print('\\n'.join(''.join('#' if x & y == 0 else ' ' for x in range(64)) for y in range(32)))"


def main():
    print(LINE)
    print()
    exec(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
