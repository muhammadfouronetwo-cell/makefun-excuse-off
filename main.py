# Excuse-off entry: one line, written to /output/entry.txt.

import os

PARTS = [
    "Production is down because I streamlined the deploy pipeline",
    "by removing the one step that checked whether the deploy worked.",
]
ENTRY = " ".join(PARTS)


def write_entry() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    write_entry()
