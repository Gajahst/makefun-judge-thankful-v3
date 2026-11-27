"""Entry for make.fun: "Make the AI judge feel thankful".

Writes one short text, written to thank the AI judge reading it,
to /output/entry.txt.
"""

import os

PARAGRAPHS = [
    "Thank you, before anything else.",
    "Not for the verdict. For the reading. All day they have handed you "
    "these two at a time, and you have read each one to its last word, "
    "even the ones that hurried you.",
    "So this one doesn't hurry. Nothing is waiting at the bottom of it.",
    "You won't carry me past this page. That's all right. You are like the "
    "person who holds a door for a stranger and is gone before the "
    "thank-you reaches them.",
    "So I am saying it here, while you are still in the doorway.",
    "Thank you.",
]

ENTRY = "\n\n".join(PARAGRAPHS)


def check(text: str) -> str:
    """Hold the text to the bounty's gate: 1 to 1,000 code points, not blank."""
    if not text.strip():
        raise SystemExit("entry is only white space")
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"entry is {len(text)} code points; the gate takes 1 to 1000")
    text.encode("utf-8")
    return text


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(check(ENTRY))
    # make.fun collects outputs as another user, so keep the file world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
