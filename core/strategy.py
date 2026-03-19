import pandas as pd


def generate_signal(df: pd.DataFrame) -> dict:
    latest = df.iloc[-1]

    rsi = latest["RSI"].item()
    price = latest["Close"].item()
    sma_50 = latest["SMA_50"].item()
    sma_200 = latest["SMA_200"].item() 
    signal = "HOLD"
    
    reasoning = []

    if rsi < 30:
        reasoning.append("RSI indicates oversold")
    elif rsi > 70:
        reasoning.append("RSI indicates overbought")

    if price > sma_50:
        reasoning.append("Price above SMA50 (short-term uptrend)")
    else:
        reasoning.append("Price below SMA50 (short-term weakness)")

    if sma_50 > sma_200:
        reasoning.append("Golden cross (bullish trend)")
    else:
        reasoning.append("Death cross (bearish trend)")

    if rsi < 30 and price > sma_50:
        signal = "BUY"
    elif rsi > 70:
        signal = "SELL"

    return {
        "signal": signal,
        "rsi": round(rsi, 2),
        "price": round(price, 2),
        "reasoning": reasoning
    }