from data.fetch_data import fetch_stock_data
from core.indicators import add_indicators
from core.strategy import generate_signal


def main():
    ticker = "AAPL"

    df = fetch_stock_data(ticker)
    df = add_indicators(df)

    result = generate_signal(df)

    print("\n=== SIGNAL OUTPUT ===")
    print(result)


if __name__ == "__main__":
    main()