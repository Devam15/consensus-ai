import pandas as pd

def calculate_sma(series: pd.Series, window: int) -> pd.Series:
    return series.rolling(window=window).mean()

def calculate_rsi(series: pd.Series, period: int = 14) -> pd.Series:
    delta = series.diff()

    gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()

    rs = gain/loss
    rsi = 100 - (100 / (1 + rs))

    return rsi

def add_indicators(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df["SMA_50"] = calculate_sma(df["Close"], 50)
    df["SMA_200"] = calculate_sma(df["Close"], 200)
    df["RSI"] = calculate_rsi(df["Close"])

    return df