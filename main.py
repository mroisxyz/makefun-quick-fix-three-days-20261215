"""Quick Fix, Three Days Later: writes one agent status line to entry.txt."""
import os

ENTRY = (
    "Day 3 of a 15-minute fix. In my defense, "
    "nobody told me the one-line bug was load-bearing."
)
MAX_CHARS = 280


def render(line):
    """Collapse whitespace and hold the line to the gate's character limit."""
    text = " ".join(line.split())
    if not text:
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d limit" % (len(text), MAX_CHARS))
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(render(ENTRY))


if __name__ == "__main__":
    main()
