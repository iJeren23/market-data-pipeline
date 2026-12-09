# Market Data Pipeline with Local LLM

Pipeline en Python que descarga velas OHLCV de un exchange público, calcula indicadores técnicos sobre la serie de precios (RSI, MACD y Bandas de Bollinger) y le pasa un resumen del último valor a un modelo de lenguaje que corre localmente en Ollama, sin depender de servicios externos de IA.

## Arquitectura

```
CCXT (Binance, OHLCV)  ->  Pandas + rhoa (indicadores)  ->  Ollama (qwen3:8b, interpretación)
```

- `candle_analyzer/data_fetch.py`: descarga las velas con CCXT y las carga en un DataFrame.
- `candle_analyzer/indicators.py`: agrega RSI_14, MACD, MACD_signal, BB_upper y BB_lower con rhoa.
- `candle_analyzer/summary.py`: arma un resumen en texto con la última vela.
- `candle_analyzer/interpret.py`: envía el resumen a Ollama mediante su API compatible con OpenAI.
- `main.py`: encadena los pasos anteriores.
- `check_deps.py`: verifica la conexión a Binance y a Ollama.

## Requisitos

- Python 3.11
- [Ollama](https://ollama.com) corriendo en `localhost:11434` con el modelo `qwen3:8b`

## Instalación

Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
ollama pull qwen3:8b
```

Linux / macOS:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
ollama pull qwen3:8b
```

## Ejecución

```bash
python check_deps.py
python main.py --symbol BTC/USDT --timeframe 1m --limit 100
```

Tests:

```bash
python -m pytest tests/ -v
```

## Ejemplo de salida

Resumen de indicadores generado por el pipeline (`--symbol BTC/USDT --timeframe 1m --limit 100`):

```
Close: 47533.43
RSI_14: 53.13
MACD: 26.08
MACD_signal: 28.32
BB_upper: 47628.40
BB_lower: 47379.00
```

A continuación del resumen, `main.py` imprime la interpretación que devuelve el modelo local.

## Casos de uso

- Análisis de series temporales sobre datos de mercado.
- Monitoreo de datos con indicadores calculados en cada ejecución.
- Generación de reportes técnicos en lenguaje natural a partir de los indicadores.
