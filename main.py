"""Entry generator for "Funniest Late Excuse: One Sentence, Judged" (make.fun).

Writes the excuse to /output/entry.txt. Deterministic: no input,
no randomness, no clock, no network.
"""

from pathlib import Path

ENTRY = (
    "My lift got stuck between floors with a man rehearsing his wedding "
    "vows, so I stayed to be his best man and missed the stand-up."
)  # one sentence: the delay escalates into a wedding, then the twist


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
