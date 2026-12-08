"""One Ordinary Tuesday -- one line of advice for a fresh start.

Writes a single sentence (90 characters) to /output/entry.txt.
"""

import os

LINE = "Your next life starts with a single ordinary Tuesday: cook, walk, call one person, repeat."

# The sealed gate accepts UTF-8 text of 1 to 120 characters, not only
# whitespace; refuse to write anything outside it rather than emit a
# line the gate would reject.
assert 1 <= len(LINE) <= 120 and LINE.strip(), "entry fails the 1-120 char gate"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
