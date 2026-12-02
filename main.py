"""Write a one-line one-star review of Planet Earth to entry.txt.

The entry is written to $MAKEFUN_OUTPUT_DIR/entry.txt when set,
otherwise to ./output/entry.txt. Standard library only, no network.
"""

import os

ENTRY_TEXT = "One star: asked for a refund on my knees and got gravity instead. Four billion years old and still no warranty."


def write_entry(path):
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY_TEXT


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    write_entry(path)


if __name__ == "__main__":
    main()
