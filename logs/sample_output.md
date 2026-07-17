# Sample Log Output — Live Binance Futures Testnet Orders

All logs below are from **real orders placed on Binance Futures Testnet** on 2026-07-17.

---

## 1. MARKET BUY — BTCUSDT (Order ID: 22250269260)

```
2026-07-17 11:31:16 | INFO     | trading_bot | Order request summary printed.
2026-07-17 11:31:16 | INFO     | trading_bot.orders | Order params built: {'symbol': 'BTCUSDT', 'side': 'BUY', 'type': 'MARKET', 'quantity': 0.001}
2026-07-17 11:31:16 | INFO     | trading_bot.client | Placing order: symbol=BTCUSDT side=BUY type=MARKET qty=0.001
2026-07-17 11:31:16 | DEBUG    | trading_bot.client | REQUEST  POST /fapi/v1/order params={'symbol': 'BTCUSDT', 'side': 'BUY', 'type': 'MARKET', 'quantity': 0.001, 'timestamp': 1784268076332}
2026-07-17 11:31:18 | DEBUG    | trading_bot.client | RESPONSE POST /fapi/v1/order → 200 {'orderId': 22250269260, 'symbol': 'BTCUSDT', 'status': 'NEW', 'clientOrderId': 'pE9LJgwuPVfVbY3OlFRmGz', 'price': '0.00', 'origQty': '0.0010', 'executedQty': '0.0000', 'cumQty': '0.0000', 'timeInForce': 'GTC', 'type': 'MARKET', 'side': 'BUY', 'updateTime': 1784268079512}
2026-07-17 11:31:18 | INFO     | trading_bot | Order placed successfully — status: NEW
```

## 2. LIMIT SELL — ETHUSDT @ 5000 (Order ID: 13592851128)

```
2026-07-17 11:31:39 | INFO     | trading_bot | Order request summary printed.
2026-07-17 11:31:39 | INFO     | trading_bot.orders | Order params built: {'symbol': 'ETHUSDT', 'side': 'SELL', 'type': 'LIMIT', 'quantity': 0.01, 'price': 5000.0, 'timeInForce': 'GTC'}
2026-07-17 11:31:39 | INFO     | trading_bot.client | Placing order: symbol=ETHUSDT side=SELL type=LIMIT qty=0.01
2026-07-17 11:31:39 | DEBUG    | trading_bot.client | REQUEST  POST /fapi/v1/order params={'symbol': 'ETHUSDT', 'side': 'SELL', 'type': 'LIMIT', 'quantity': 0.01, 'price': 5000.0, 'timeInForce': 'GTC', 'timestamp': 1784268099501}
2026-07-17 11:31:41 | DEBUG    | trading_bot.client | RESPONSE POST /fapi/v1/order → 200 {'orderId': 13592851128, 'symbol': 'ETHUSDT', 'status': 'NEW', 'clientOrderId': 'y7fU1WjMeXydptlXeDGjae', 'price': '5000.00', 'origQty': '0.010', 'executedQty': '0.000', 'cumQty': '0.000', 'timeInForce': 'GTC', 'type': 'LIMIT', 'side': 'SELL', 'updateTime': 1784268102250}
2026-07-17 11:31:41 | INFO     | trading_bot | Order placed successfully — status: NEW
```

## 3. MARKET SELL — BTCUSDT (Order ID: 22251122807)

```
2026-07-17 11:36:09 | INFO     | trading_bot | Order request summary printed.
2026-07-17 11:36:09 | INFO     | trading_bot.orders | Order params built: {'symbol': 'BTCUSDT', 'side': 'SELL', 'type': 'MARKET', 'quantity': 0.001}
2026-07-17 11:36:09 | INFO     | trading_bot.client | Placing order: symbol=BTCUSDT side=SELL type=MARKET qty=0.001
2026-07-17 11:36:09 | DEBUG    | trading_bot.client | REQUEST  POST /fapi/v1/order params={'symbol': 'BTCUSDT', 'side': 'SELL', 'type': 'MARKET', 'quantity': 0.001, 'timestamp': 1784268369052}
2026-07-17 11:36:09 | DEBUG    | trading_bot.client | RESPONSE POST /fapi/v1/order → 200 {'orderId': 22251122807, 'symbol': 'BTCUSDT', 'status': 'NEW', 'clientOrderId': 'C1Cz85uSyK7VpBAsNcHre0', 'price': '0.00', 'origQty': '0.0010', 'executedQty': '0.0000', 'cumQty': '0.0000', 'timeInForce': 'GTC', 'type': 'MARKET', 'side': 'SELL', 'updateTime': 1784268371023}
2026-07-17 11:36:09 | INFO     | trading_bot | Order placed successfully — status: NEW
```

## 4. LIMIT BUY — ETHUSDT @ 1800 (Order ID: 13593253316)

```
2026-07-17 11:36:37 | INFO     | trading_bot | Order request summary printed.
2026-07-17 11:36:37 | INFO     | trading_bot.orders | Order params built: {'symbol': 'ETHUSDT', 'side': 'BUY', 'type': 'LIMIT', 'quantity': 0.05, 'price': 1800.0, 'timeInForce': 'GTC'}
2026-07-17 11:36:37 | INFO     | trading_bot.client | Placing order: symbol=ETHUSDT side=BUY type=LIMIT qty=0.05
2026-07-17 11:36:37 | DEBUG    | trading_bot.client | REQUEST  POST /fapi/v1/order params={'symbol': 'ETHUSDT', 'side': 'BUY', 'type': 'LIMIT', 'quantity': 0.05, 'price': 1800.0, 'timeInForce': 'GTC', 'timestamp': 1784268397605}
2026-07-17 11:36:38 | DEBUG    | trading_bot.client | RESPONSE POST /fapi/v1/order → 200 {'orderId': 13593253316, 'symbol': 'ETHUSDT', 'status': 'NEW', 'clientOrderId': 'ZVnuPXt6DsQ1SrStCT0Wjy', 'price': '1800.00', 'origQty': '0.050', 'executedQty': '0.000', 'cumQty': '0.000', 'timeInForce': 'GTC', 'type': 'LIMIT', 'side': 'BUY', 'updateTime': 1784268399672}
2026-07-17 11:36:38 | INFO     | trading_bot | Order placed successfully — status: NEW
```

## 5. MARKET BUY — BNBUSDT (Order ID: 2119874728)

```
2026-07-17 11:36:50 | INFO     | trading_bot | Order request summary printed.
2026-07-17 11:36:50 | INFO     | trading_bot.orders | Order params built: {'symbol': 'BNBUSDT', 'side': 'BUY', 'type': 'MARKET', 'quantity': 0.1}
2026-07-17 11:36:50 | INFO     | trading_bot.client | Placing order: symbol=BNBUSDT side=BUY type=MARKET qty=0.1
2026-07-17 11:36:50 | DEBUG    | trading_bot.client | REQUEST  POST /fapi/v1/order params={'symbol': 'BNBUSDT', 'side': 'BUY', 'type': 'MARKET', 'quantity': 0.1, 'timestamp': 1784268410365}
2026-07-17 11:36:51 | DEBUG    | trading_bot.client | RESPONSE POST /fapi/v1/order → 200 {'orderId': 2119874728, 'symbol': 'BNBUSDT', 'status': 'NEW', 'clientOrderId': 'E4xx4i8nKN5564OJxsD3zI', 'price': '0.000', 'origQty': '0.10', 'executedQty': '0.00', 'cumQty': '0.00', 'timeInForce': 'GTC', 'type': 'MARKET', 'side': 'BUY', 'updateTime': 1784268412657}
2026-07-17 11:36:51 | INFO     | trading_bot | Order placed successfully — status: NEW
```

---

## API Error Example — Price Out of Range

```
2026-07-17 11:36:22 | INFO     | trading_bot | Order request summary printed.
2026-07-17 11:36:22 | INFO     | trading_bot.orders | Order params built: {'symbol': 'ETHUSDT', 'side': 'BUY', 'type': 'LIMIT', 'quantity': 0.05, 'price': 2000.0, 'timeInForce': 'GTC'}
2026-07-17 11:36:22 | INFO     | trading_bot.client | Placing order: symbol=ETHUSDT side=BUY type=LIMIT qty=0.05
2026-07-17 11:36:22 | DEBUG    | trading_bot.client | REQUEST  POST /fapi/v1/order params={'symbol': 'ETHUSDT', 'side': 'BUY', 'type': 'LIMIT', 'quantity': 0.05, 'price': 2000.0, 'timeInForce': 'GTC', 'timestamp': 1784268382089}
2026-07-17 11:36:22 | DEBUG    | trading_bot.client | RESPONSE POST /fapi/v1/order → 400 {'code': -4016, 'msg': "Limit price can't be higher than 1918.99."}
2026-07-17 11:36:22 | ERROR    | trading_bot.client | API error -4016: Limit price can't be higher than 1918.99. (HTTP 400)
2026-07-17 11:36:22 | ERROR    | trading_bot | API error while placing order: Binance API error -4016: Limit price can't be higher than 1918.99. (HTTP 400)
```

## Validation Error Examples

```
2026-07-17 11:21:21 | ERROR    | trading_bot | Validation error: Price is required for LIMIT orders.
2026-07-17 11:21:31 | ERROR    | trading_bot | Validation error: Invalid symbol 'INVALID!'. Expected 2-20 uppercase alphanumeric characters (e.g. BTCUSDT).
```

## Secret Redaction

```
2026-07-17 11:21:27 | ERROR    | trading_bot | [REDACTED — contains secret field]
```
