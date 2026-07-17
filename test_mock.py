#!/usr/bin/env python3
"""
Mock test — simulates full order flow without real API keys.
Generates sample log file entries for MARKET and LIMIT orders.
"""

import sys
import os
import json
from unittest.mock import patch, MagicMock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from bot.logging_config import setup_logging
from bot.client import BinanceFuturesClient
from bot.orders import place_order, format_order_summary, format_order_response


def mock_market_response():
    return {
        "orderId": 283194212,
        "symbol": "BTCUSDT",
        "status": "FILLED",
        "clientOrderId": "mock_market_001",
        "price": "0.00000000",
        "avgPrice": "103456.20000000",
        "origQty": "0.001",
        "executedQty": "0.001",
        "cumQuote": "103.45620000",
        "timeInForce": "GTC",
        "type": "MARKET",
        "side": "BUY",
        "updateTime": 1721212800000,
    }


def mock_limit_response():
    return {
        "orderId": 283194213,
        "symbol": "ETHUSDT",
        "status": "NEW",
        "clientOrderId": "mock_limit_001",
        "price": "3500.00000000",
        "avgPrice": "0.00000000",
        "origQty": "0.01",
        "executedQty": "0.00",
        "cumQuote": "0.00000000",
        "timeInForce": "GTC",
        "type": "LIMIT",
        "side": "SELL",
        "updateTime": 1721212801000,
    }


def run_mock_test():
    logger = setup_logging(verbose=True)
    logger.info("=" * 60)
    logger.info("MOCK TEST RUN — Simulating order flow without real API")
    logger.info("=" * 60)

    # ── Test 1: MARKET BUY ──────────────────────────────────────────
    print("\n" + "=" * 50)
    print("TEST 1: MARKET BUY — BTCUSDT 0.001")
    print("=" * 50)

    summary = format_order_summary("BTCUSDT", "BUY", "MARKET", 0.001)
    print(f"\n{summary}\n")

    with patch.object(BinanceFuturesClient, "__init__", return_value=None), \
         patch.object(BinanceFuturesClient, "place_order", return_value=mock_market_response()):
        client = BinanceFuturesClient.__new__(BinanceFuturesClient)
        response = place_order(client, "BTCUSDT", "BUY", "MARKET", 0.001)
        resp_text = format_order_response(response)
        print(f"{resp_text}\n")
        print("✅ Order placed successfully!\n")
        logger.info("MARKET BUY test passed — status: %s", response["status"])

    # ── Test 2: LIMIT SELL ──────────────────────────────────────────
    print("\n" + "=" * 50)
    print("TEST 2: LIMIT SELL — ETHUSDT 0.01 @ 3500")
    print("=" * 50)

    summary = format_order_summary("ETHUSDT", "SELL", "LIMIT", 0.01, 3500.0)
    print(f"\n{summary}\n")

    with patch.object(BinanceFuturesClient, "__init__", return_value=None), \
         patch.object(BinanceFuturesClient, "place_order", return_value=mock_limit_response()):
        client = BinanceFuturesClient.__new__(BinanceFuturesClient)
        response = place_order(client, "ETHUSDT", "SELL", "LIMIT", 0.01, 3500.0)
        resp_text = format_order_response(response)
        print(f"{resp_text}\n")
        print("✅ Order placed successfully!\n")
        logger.info("LIMIT SELL test passed — status: %s", response["status"])

    logger.info("=" * 60)
    logger.info("ALL MOCK TESTS PASSED")
    logger.info("=" * 60)

    print("\n✅ All mock tests passed. Check logs/trading_bot.log for log entries.")


if __name__ == "__main__":
    run_mock_test()
