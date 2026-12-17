"""Emit one overeager cron confession."""

import os
from pathlib import Path

CONFESSION = (
    "I treated 'monthly' as a minimum: running every minute gave "
    "1,439 bonus reports; my cron job isn't broken, just wildly committed."
)
CEILING = 140  # enthusiasm is welcome; overflow is not


def deliver() -> None:
    if not 1 <= len(CONFESSION) <= CEILING:
        raise ValueError(f"confession length {len(CONFESSION)} outside 1..{CEILING}")
    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(CONFESSION + "\n", encoding="utf-8")
    print(len(CONFESSION))


if __name__ == "__main__":
    deliver()
