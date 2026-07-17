# Binance Futures Testnet Trading Bot

A CLI-based trading bot that places **Market** and **Limit** orders on **Binance Futures Testnet (USDT-M)**, with clean architecture, structured logging, and robust error handling.

---

## Table of Contents

- [Features](#features)
- [Project Structure](#project-structure)
- [Setup](#setup)
- [Usage](#usage)
- [Examples](#examples)
- [Sample Log Output](#sample-log-output)
- [Error Handling](#error-handling)
- [Assumptions](#assumptions)

---

## Features

- **Market & Limit orders** on Binance Futures Testnet (USDT-M)
- **BUY and SELL** sides fully supported
- **CLI interface** (argparse) with full input validation
- **Separated architecture**: API client layer → order logic layer → CLI layer
- **Dual logging**: DEBUG-level file logs + INFO-level console output
- **Secret redaction**: API keys/secrets are never written to log files
- **Graceful error handling**: Invalid input, API errors, and network failures produce clear messages without crashing

- **Bonus: Interactive mode** (`python interactive.py`) with guided prompts, menus, and confirmation

---

## Project Structure

```
trading_bot/
├── bot/
│   ├── __init__.py          # Package init
│   ├── client.py            # Binance REST client (HMAC signing, HTTP, error handling)
│   ├── orders.py            # Order building, placement, and response formatting
│   ├── validators.py        # Input validation (symbol, side, type, quantity, price)
│   └── logging_config.py    # Dual file+console logging with secret redaction
├── logs/
│   └── trading_bot.log      # Runtime log output (gitignored)
├── cli.py                   # CLI entry point (argparse)
├── interactive.py           # Bonus: Interactive guided prompts mode
├── test_mock.py             # Mock test — simulates orders without API keys
├── .env.example             # Template for API credentials
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Setup

### Prerequisites

- Python 3.8+
- A [Binance Futures Testnet](https://testnet.binancefuture.com/) account with API credentials

### 1. Clone the repository

```bash
git clone <repo-url>
cd trading_bot
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API credentials

```bash
cp .env.example .env
```

Edit `.env` and fill in your Binance Futures Testnet API key and secret:

```env
BINANCE_API_KEY=your_testnet_api_key_here
BINANCE_API_SECRET=your_testnet_api_secret_here
```

> **⚠️ Never commit `.env` to version control.** It is included in `.gitignore`.

---

## Usage

```bash
python cli.py --symbol <SYMBOL> --side <BUY|SELL> --type <MARKET|LIMIT> --quantity <QTY> [--price <PRICE>] [--verbose]
```

| Argument       | Required | Description                                      |
|----------------|----------|--------------------------------------------------|
| `--symbol, -s` | ✅       | Trading pair (e.g. `BTCUSDT`)                    |
| `--side`       | ✅       | Order side: `BUY` or `SELL`                      |
| `--type, -t`   | ✅       | Order type: `MARKET` or `LIMIT`                  |
| `--quantity, -q` | ✅     | Order quantity (e.g. `0.001`)                     |
| `--price, -p`  | LIMIT only | Limit price (required for LIMIT, ignored for MARKET) |
| `--verbose, -v` | ❌      | Enable DEBUG console output                       |

---

## Examples

### Market BUY Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

**Output:**
```
╔══════════════════════════════════════════╗
║           ORDER REQUEST SUMMARY          ║
╠══════════════════════════════════════════╣
║  Symbol     : BTCUSDT                    ║
║  Side       : BUY                        ║
║  Type       : MARKET                     ║
║  Quantity   : 0.001                      ║
╚══════════════════════════════════════════╝

╔══════════════════════════════════════════╗
║           ORDER RESPONSE DETAILS         ║
╠══════════════════════════════════════════╣
║  Order ID   : 283194212                  ║
║  Status     : FILLED                     ║
║  Executed   : 0.001                      ║
║  Avg Price  : 103456.20000000            ║
╚══════════════════════════════════════════╝

✅ Order placed successfully!
```

### Limit SELL Order

```bash
python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.01 --price 3500
```

**Output:**
```
╔══════════════════════════════════════════╗
║           ORDER REQUEST SUMMARY          ║
╠══════════════════════════════════════════╣
║  Symbol     : ETHUSDT                    ║
║  Side       : SELL                       ║
║  Type       : LIMIT                      ║
║  Quantity   : 0.01                       ║
║  Price      : 3500.0                     ║
╚══════════════════════════════════════════╝

╔══════════════════════════════════════════╗
║           ORDER RESPONSE DETAILS         ║
╠══════════════════════════════════════════╣
║  Order ID   : 283194213                  ║
║  Status     : NEW                        ║
║  Executed   : 0.00                       ║
║  Avg Price  : N/A                        ║
╚══════════════════════════════════════════╝

✅ Order placed successfully!
```

### Validation Error — Missing Price for LIMIT

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001
```

**Output:**
```
❌ Validation Error: Price is required for LIMIT orders.
```

### Run Mock Tests (no API keys needed)

```bash
python test_mock.py
```

### Interactive Mode (Bonus)

```bash
python interactive.py
```

This launches a guided prompt experience:
```
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║   ⚡  Binance Futures Testnet Trading Bot  ⚡            ║
║                                                          ║
║   Interactive Mode — follow the prompts below            ║
║   Type 'q' at any prompt to quit                         ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝

  Symbol (e.g. BTCUSDT): BTCUSDT

  Order Side:
    [1] BUY
    [2] SELL
  Select (1-2): 1

  Order Type:
    [1] MARKET
    [2] LIMIT
  Select (1-2): 1

  Quantity (e.g. 0.001): 0.001

  [Order Summary displayed]
  Confirm order? (y/n): y
```

---

## Sample Log Output

Below are **real log entries** from `logs/trading_bot.log` produced during live testnet trading:

**MARKET BUY — BTCUSDT (Order ID: 22250269260):**
```
2026-07-17 11:31:16 | INFO     | trading_bot | Order request summary printed.
2026-07-17 11:31:16 | INFO     | trading_bot.orders | Order params built: {'symbol': 'BTCUSDT', 'side': 'BUY', 'type': 'MARKET', 'quantity': 0.001}
2026-07-17 11:31:16 | INFO     | trading_bot.client | Placing order: symbol=BTCUSDT side=BUY type=MARKET qty=0.001
2026-07-17 11:31:16 | DEBUG    | trading_bot.client | REQUEST  POST /fapi/v1/order params={'symbol': 'BTCUSDT', 'side': 'BUY', 'type': 'MARKET', 'quantity': 0.001, 'timestamp': 1784268076332}
2026-07-17 11:31:18 | DEBUG    | trading_bot.client | RESPONSE POST /fapi/v1/order → 200 {'orderId': 22250269260, 'symbol': 'BTCUSDT', 'status': 'NEW', ...}
2026-07-17 11:31:18 | INFO     | trading_bot | Order placed successfully — status: NEW
```

**LIMIT SELL — ETHUSDT @ 5000 (Order ID: 13592851128):**
```
2026-07-17 11:31:39 | INFO     | trading_bot | Order request summary printed.
2026-07-17 11:31:39 | INFO     | trading_bot.orders | Order params built: {'symbol': 'ETHUSDT', 'side': 'SELL', 'type': 'LIMIT', 'quantity': 0.01, 'price': 5000.0, 'timeInForce': 'GTC'}
2026-07-17 11:31:39 | INFO     | trading_bot.client | Placing order: symbol=ETHUSDT side=SELL type=LIMIT qty=0.01
2026-07-17 11:31:39 | DEBUG    | trading_bot.client | REQUEST  POST /fapi/v1/order params={'symbol': 'ETHUSDT', 'side': 'SELL', 'type': 'LIMIT', 'quantity': 0.01, 'price': 5000.0, 'timeInForce': 'GTC', 'timestamp': 1784268099501}
2026-07-17 11:31:41 | DEBUG    | trading_bot.client | RESPONSE POST /fapi/v1/order → 200 {'orderId': 13592851128, 'symbol': 'ETHUSDT', 'status': 'NEW', ...}
2026-07-17 11:31:41 | INFO     | trading_bot | Order placed successfully — status: NEW
```

**Validation errors are also logged:**
```
2026-07-17 11:21:21 | ERROR    | trading_bot | Validation error: Price is required for LIMIT orders.
2026-07-17 11:21:31 | ERROR    | trading_bot | Validation error: Invalid symbol 'INVALID!'. Expected 2-20 uppercase alphanumeric characters (e.g. BTCUSDT).
```

**Secret redaction in action:**
```
2026-07-17 11:21:27 | ERROR    | trading_bot | [REDACTED — contains secret field]
```

---

## Error Handling

| Scenario                | Behaviour                                         |
|------------------------|----------------------------------------------------|
| Invalid symbol          | `❌ Validation Error: Invalid symbol '...'`        |
| Invalid side            | Rejected by argparse choices (`BUY`/`SELL`)        |
| Missing price (LIMIT)   | `❌ Validation Error: Price is required for LIMIT`  |
| Negative quantity       | `❌ Validation Error: Quantity must be positive`    |
| Missing API keys        | `❌ Configuration Error: API key and secret are required…` |
| Binance API error       | `❌ API Error: Binance API error -XXXX: …`         |
| Network failure         | `❌ Network Error: …` + retry suggestion           |
| Unexpected exception    | Full stack trace logged to file; clean message on console |

---

## Assumptions

1. **Binance Futures Testnet** is used for all API interactions (`https://testnet.binancefuture.com`). No real funds are at risk.
2. **Direct REST calls** (`requests` library) are used instead of `python-binance` for full control over the API layer and minimal dependencies.
3. **HMAC-SHA256 signing** follows the official Binance API documentation.
4. **Limit orders** use `timeInForce=GTC` (Good-Till-Cancel) by default.
5. **API credentials** are read from environment variables (`BINANCE_API_KEY`, `BINANCE_API_SECRET`) or a `.env` file. They are never hardcoded or logged.
6. **Symbol validation** is format-based (2-20 uppercase alphanumeric). Server-side validation handles unknown symbols.
7. The bot does **not** manage position state, trailing stops, or polling — it is a single-order CLI tool as specified.

---

## Dependencies

| Package        | Purpose               |
|----------------|-----------------------|
| `requests`     | HTTP client for REST API calls |
| `python-dotenv`| Load `.env` file into environment |

Both are listed in `requirements.txt`.
