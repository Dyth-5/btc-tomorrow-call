import os

TEXT = (
    "BTC closes tomorrow at $49,850: a third straight $500M+ spot-ETF "
    "inflow day forces the crowded $50K short wall to cover into the close."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
