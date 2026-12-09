import numpy as np
import pandas as pd
import pytest

from candle_analyzer.indicators import add_indicators

NEW_COLUMNS = ["RSI_14", "MACD", "MACD_signal", "BB_upper", "BB_lower"]


@pytest.fixture
def candles() -> pd.DataFrame:
    rng = np.random.default_rng(42)
    n = 50
    close = 100 + rng.normal(0, 1, n).cumsum()
    open_ = close + rng.normal(0, 0.5, n)
    high = np.maximum(open_, close) + rng.uniform(0, 1, n)
    low = np.minimum(open_, close) - rng.uniform(0, 1, n)
    volume = rng.uniform(10, 100, n)
    ts = np.arange(n) * 60_000
    return pd.DataFrame(
        {"ts": ts, "open": open_, "high": high, "low": low, "close": close, "volume": volume}
    )


def test_add_indicators_adds_five_columns(candles):
    result = add_indicators(candles)
    for col in NEW_COLUMNS:
        assert col in result.columns
    assert len(result.columns) == len(candles.columns) + 5


def test_add_indicators_does_not_mutate_original(candles):
    original = candles.copy()
    add_indicators(candles)
    assert list(candles.columns) == list(original.columns)
    pd.testing.assert_frame_equal(candles, original)
