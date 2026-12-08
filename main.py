"""Write the one-line production excuse to /output/entry.txt."""

import os

EXCUSE = (
    "I set the cache TTL to forever to cut latency; checkout now sells "
    "yesterday's prices with total confidence, and the database is "
    "enjoying its first day off since 2019."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 180, "excuse must fit the 180-character gate"
    assert "\n" not in EXCUSE, "excuse must stay on one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
