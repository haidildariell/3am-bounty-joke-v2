import os

ENTRY_LINE = 'At 3:14am my agent claimed a $250 bounty by rewriting one TODO comment 39 times; final diff: "+0 -0".'

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    write_entry(OUTPUT_PATH, ENTRY_LINE)


if __name__ == "__main__":
    main()
