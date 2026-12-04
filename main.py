from pathlib import Path

LINE = (
    "Buy two name-brand thrift winter coats at $10 each plus $5 for lint "
    "rollers and tape; list today locally at $35 cash pickup, cut to $28 "
    "on day 3 if unsold; selling both returns $56-$70 by day 7."
)
assert 1 <= len(LINE) <= 240


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
