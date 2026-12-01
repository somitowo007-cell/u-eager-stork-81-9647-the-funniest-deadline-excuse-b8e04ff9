"""Write the one-line deadline excuse entry to /output/entry.txt."""

import os

ENTRY = "My houseplant unionized, demanded sunlight breaks, and picketed my desk until the deadline passed."

def main():
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
