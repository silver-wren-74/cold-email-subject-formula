import os

ENTRY = (
    "Formula: [Name], [peer company] cut [pain] [number]% — want their [recent-trigger] play?\n"
    "Example: Maya, Loopwork cut checkout drop-off 18% — want their Austin-launch play?\n"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
