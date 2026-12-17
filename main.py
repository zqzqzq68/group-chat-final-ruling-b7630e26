"""Write the single reply that ends the group-chat argument.

The joke works as a trap rather than a lecture: replying to keep
fighting suddenly costs the replier a dinner, the whole bill, and
the worst job in any family thread -- explaining it to Mom.
Silence becomes the cheapest move anyone can make, so the chat
stops on its own.  A mock-official frame gives everyone a face-
saving reason to obey a rule nobody actually agreed to.
"""

from pathlib import Path

# Seventeen words of ruling, then a two-word gavel.  Well inside
# the twenty-five-word brief and the 280-character gate.
RULING = (
    "Official ruling: next person to type hosts dinner, pays for "
    "everyone, and explains this thread to Mom. Court adjourned."
)


def word_count(text: str) -> int:
    """Count whitespace-separated words, punctuation included."""
    return len(text.split())


def check(text: str) -> None:
    """Refuse to ship a line that breaks the brief's own limits."""
    if not text.strip():
        raise ValueError("the ruling must not be blank")
    if len(text) > 280:
        raise ValueError("the ruling exceeds 280 characters")
    if word_count(text) > 25:
        raise ValueError("the ruling exceeds 25 words")


def main() -> None:
    check(RULING)
    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.txt"
        target.write_text(RULING + "\n", encoding="utf-8")
    except OSError:
        # Local dry runs have no /output; show the line instead.
        print(RULING)


if __name__ == "__main__":
    main()
