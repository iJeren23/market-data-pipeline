import ccxt
import pandas as pd


def fetch_candles(symbol: str, timeframe: str, limit: int) -> pd.DataFrame:
    exchange = ccxt.binance({"enableRateLimit": True})
    ohlcv = exchange.fetch_ohlcv(symbol, timeframe, limit=limit)
    if len(ohlcv) < 20:
        raise ValueError(f"Not enough candles: got {len(ohlcv)}, need at least 20")
    df = pd.DataFrame(ohlcv, columns=["ts", "open", "high", "low", "close", "volume"])
    df[["open", "high", "low", "close"]] = df[["open", "high", "low", "close"]].astype(float)
    return df
