import pandas as pd


def build_summary(df: pd.DataFrame) -> str:
    last = df.iloc[-1]
    lines = [
        f"Close: {last['close']:.2f}",
        f"RSI_14: {last['RSI_14']:.2f}",
        f"MACD: {last['MACD']:.2f}",
        f"MACD_signal: {last['MACD_signal']:.2f}",
        f"BB_upper: {last['BB_upper']:.2f}",
        f"BB_lower: {last['BB_lower']:.2f}",
    ]
    return "\n".join(lines)
