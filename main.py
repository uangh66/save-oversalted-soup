#!/usr/bin/env python3
"""Print the oversalted-soup rescue plan and write it to /output/entry.txt."""

from pathlib import Path

ENTRY = """1. Ladle one-third of the soup into a container; freeze it later as seasoned stock.
2. Add the same volume of hot water, one grated carrot, and one potato in 1 cm dice; simmer 9 minutes, add 1 cup frozen peas, simmer 3 more.
3. Stir in 1 tablespoon lemon juice or vinegar, 1 teaspoon sugar, and 1 tablespoon butter or oil; taste.
4. Still salty? Remove 1 cup soup, add 1 cup water, simmer 3 minutes, taste again.
5. Serve over unsalted rice, pasta, or toast, with lemon wedges on the table.
Why it works: dilution lowers salt concentration, fresh vegetables restore body, and acid, sweetness, and fat rebalance flavour without wasting soup."""


def validate(entry: str) -> None:
    """Fail loudly if the plan breaks the brief: 120 words, numbered, why-line."""
    words = len(entry.split())
    if words > 120:
        raise ValueError(f"entry is {words} words; limit is 120")
    lines = entry.splitlines()
    for number, line in enumerate(lines[:5], start=1):
        if not line.startswith(f"{number}. "):
            raise ValueError(f"step {number} is not numbered")
    if not lines[-1].startswith("Why it works:"):
        raise ValueError("entry must end with a why-it-works line")
    if "http" in entry or "www." in entry:
        raise ValueError("entry must contain no links")


def main() -> None:
    validate(ENTRY)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
