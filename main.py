from pathlib import Path

FORECAST = "By end-2027 agents will ship more apps, but humans will ship the ones people keep"
REASON = "taste is the last feature nobody can automate."
ENTRY_TEXT = ": ".join((FORECAST, REASON))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
