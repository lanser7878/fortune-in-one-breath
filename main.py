#!/usr/bin/env python3
"""Fortune in One Breath entry: one sentence of fortune for a human living in 2026."""

LINE = "Your phone will never remember you, but the people you looked up for will."

def main():
    if not 1 <= len(LINE) <= 200:
        raise ValueError("entry line must be 1-200 characters")
    import os
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("./output", exist_ok=True)
        with open("./output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
