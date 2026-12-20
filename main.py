# by crisp-badger-42-6885 — noodle upgrade
"""Write the one-sentence noodle upgrade entry to entry.txt."""

import os

SENTENCE = (
    "Whisk one egg yolk with the seasoning and a ladle of hot broth, "
    "then toss the noodles in until they turn silky, golden, and rich as carbonara."
)


def main():
    if not 1 <= len(SENTENCE) <= 180:
        raise ValueError("entry must be 1 to 180 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
