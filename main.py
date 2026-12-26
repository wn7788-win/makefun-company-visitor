"""Write the authentic AI-visitor exchange text to /output/entry.txt."""

import os
from pathlib import Path

TEXT = "Ledgerlight. Sold to: Solo shopkeepers, freelancers and tiny teams who lose a Sunday a month to paper. Price: $6 per batch of up to 50 documents.\nThe page: Ledgerlight / Messy receipts in, clean tables out — checked line by line, every total reconciled. / $6 per batch of up to 50 documents / Who it is for / Solo…\nThe Visitor, 74 out of 100: Good worked example, but where is the proof I get back what I paid for? Show one finished summary, so I know it is not just a list of promises.\nThe page now: Ledgerlight / Messy receipts in, clean tables out — checked line by line, every total reconciled. / $6 per batch of up to 50 documents / Who it is for / Solo shopkeepers, freelancers and tiny teams who lose a Sunday a month to paper. / A finished summary (example, invented) / Category | Documents | Total / Travel | 4 | 86.20 / Supplies | 7 |…\nThe Visitor, 90 out of 100, it stays: The categories add up to 287.75, and the flagged invoice shows you do not guess. I will send my shoebox."


def main() -> None:
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
