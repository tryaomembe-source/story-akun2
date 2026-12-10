#!/usr/bin/env python3
"""joyboy-story-1: one line, one whole story, <= 240 chars."""
import os

TEXT = "Eleven years after the war she still set his place at the table every night; the evening she finally gave his chair away, he walked through the door, older, thinner, asking if supper was still warm."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

if __name__ == "__main__":
    main()
