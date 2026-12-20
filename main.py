"""Write the one-line entry to entry.txt in OUTPUT_DIR (default /output)."""

import os

ENTRY_LINE = "One more book and THEN I eat the green things. Pinky promise. Pinky is in my mouth so it's legal."


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(ENTRY_LINE + "\n")

if __name__ == "__main__":
    main()
