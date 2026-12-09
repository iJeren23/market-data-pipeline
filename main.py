import argparse

from candle_analyzer.data_fetch import fetch_candles
from candle_analyzer.indicators import add_indicators
from candle_analyzer.interpret import interpret
from candle_analyzer.summary import build_summary


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--symbol", default="BTC/USDT")
    parser.add_argument("--timeframe", default="1m")
    parser.add_argument("--limit", type=int, default=100)
    args = parser.parse_args()

    df = fetch_candles(args.symbol, args.timeframe, args.limit)
    df = add_indicators(df)
    summary = build_summary(df)
    interpretation = interpret(summary)

    print(summary)
    print()
    print(interpretation)


if __name__ == "__main__":
    main()
