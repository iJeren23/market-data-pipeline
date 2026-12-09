import pandas as pd
import rhoa  # noqa: F401


def add_indicators(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    close = out["close"]

    out["RSI_14"] = close.rhoa.indicators.rsi(window_size=14)

    macd = close.rhoa.indicators.macd()
    out["MACD"] = macd["macd"]
    out["MACD_signal"] = macd["signal"]

    bb = close.rhoa.indicators.bollinger_bands(window_size=20, num_std=2.0)
    out["BB_upper"] = bb["upper_band"]
    out["BB_lower"] = bb["lower_band"]

    return out
