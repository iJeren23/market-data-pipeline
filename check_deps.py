import json
import urllib.request

import ccxt

OLLAMA_TAGS_URL = "http://localhost:11434/api/tags"


def _reason(exc: Exception) -> str:
    message = str(exc).strip().splitlines()[0] if str(exc).strip() else ""
    return f"{type(exc).__name__}: {message}"[:200]


def check_binance() -> tuple[bool, str]:
    try:
        exchange = ccxt.binance({"enableRateLimit": True})
        ohlcv = exchange.fetch_ohlcv("BTC/USDT", "1m", limit=5)
    except Exception as exc:
        return False, _reason(exc)
    if len(ohlcv) != 5:
        return False, f"expected 5 candles, got {len(ohlcv)}"
    return True, "5 candles received"


def check_ollama() -> tuple[bool, str]:
    try:
        with urllib.request.urlopen(OLLAMA_TAGS_URL, timeout=5) as response:
            data = json.loads(response.read().decode("utf-8"))
    except json.JSONDecodeError as exc:
        return False, f"invalid JSON: {exc.msg}"
    except Exception as exc:
        return False, _reason(exc)
    models = data.get("models") if isinstance(data, dict) else None
    if not isinstance(models, list):
        return False, "response has no 'models' list"
    names = ", ".join(m.get("name", "?") for m in models) or "none"
    return True, f"{len(models)} model(s): {names}"


def main() -> None:
    for name, check in (("Binance", check_binance), ("Ollama", check_ollama)):
        ok, detail = check()
        print(f"[{'OK' if ok else 'FAIL'}] {name} - {detail}")


if __name__ == "__main__":
    main()
