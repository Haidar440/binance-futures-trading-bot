#!/usr/bin/env python3
"""
CLI entry-point for the Binance Futures Testnet Trading Bot.

Usage examples:
    # Market BUY
    python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

    # Limit SELL
    python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.01 --price 3500
"""

import argparse
import os
import sys
import logging
import traceback

from dotenv import load_dotenv

# ── Bootstrap ───────────────────────────────────────────────────────────
# Ensure the package root is on sys.path so `bot.*` imports work when
# cli.py is invoked directly (python cli.py …).
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from bot.logging_config import setup_logging
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
)
from bot.orders import place_order, format_order_summary, format_order_response
from bot.client import BinanceFuturesClient, BinanceAPIError, BinanceNetworkError


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="trading_bot",
        description="Place Market and Limit orders on Binance Futures Testnet (USDT-M).",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Examples:\n"
            "  python cli.py --symbol BTCUSDT --side BUY  --type MARKET --quantity 0.001\n"
            "  python cli.py --symbol ETHUSDT --side SELL --type LIMIT  --quantity 0.01 --price 3500\n"
        ),
    )
    parser.add_argument(
        "--symbol", "-s",
        required=True,
        help="Trading pair symbol (e.g. BTCUSDT).",
    )
    parser.add_argument(
        "--side",
        required=True,
        choices=["BUY", "SELL", "buy", "sell"],
        help="Order side: BUY or SELL.",
    )
    parser.add_argument(
        "--type", "-t",
        required=True,
        dest="order_type",
        choices=["MARKET", "LIMIT", "market", "limit"],
        help="Order type: MARKET or LIMIT.",
    )
    parser.add_argument(
        "--quantity", "-q",
        required=True,
        help="Order quantity (e.g. 0.001).",
    )
    parser.add_argument(
        "--price", "-p",
        default=None,
        help="Limit price (required for LIMIT orders).",
    )
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Enable verbose (DEBUG) console output.",
    )
    return parser


def main() -> int:
    """Main entry point. Returns 0 on success, 1 on failure."""

    # Load .env if present (before parsing, so env vars are available)
    load_dotenv()

    parser = _build_parser()
    args = parser.parse_args()

    # Setup logging
    logger = setup_logging(verbose=args.verbose)

    # ── Validate inputs ─────────────────────────────────────────────────
    try:
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.order_type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price, order_type)
    except ValueError as exc:
        logger.error("Validation error: %s", exc)
        print(f"\n❌ Validation Error: {exc}\n", file=sys.stderr)
        return 1

    # ── Print order request summary ─────────────────────────────────────
    summary = format_order_summary(symbol, side, order_type, quantity, price)
    print(f"\n{summary}\n")
    logger.info("Order request summary printed.")

    # ── Initialise client ───────────────────────────────────────────────
    api_key = os.getenv("BINANCE_API_KEY", "")
    api_secret = os.getenv("BINANCE_API_SECRET", "")

    try:
        client = BinanceFuturesClient(api_key=api_key, api_secret=api_secret)
    except ValueError as exc:
        logger.error("Client init failed: %s", exc)
        print(f"\n❌ Configuration Error: {exc}\n", file=sys.stderr)
        return 1

    # ── Place order ─────────────────────────────────────────────────────
    try:
        response = place_order(client, symbol, side, order_type, quantity, price)
    except BinanceAPIError as exc:
        logger.error("API error while placing order: %s", exc)
        logger.debug(traceback.format_exc())
        print(f"\n❌ API Error: {exc}\n", file=sys.stderr)
        return 1
    except BinanceNetworkError as exc:
        logger.error("Network error while placing order: %s", exc)
        logger.debug(traceback.format_exc())
        print(f"\n❌ Network Error: {exc}\n", file=sys.stderr)
        print("Please check your internet connection and try again.", file=sys.stderr)
        return 1
    except Exception as exc:
        logger.exception("Unexpected error while placing order")
        print(f"\n❌ Unexpected Error: {exc}\n", file=sys.stderr)
        return 1

    # ── Print order response ────────────────────────────────────────────
    resp_text = format_order_response(response)
    print(f"{resp_text}\n")

    status = response.get("status", "UNKNOWN")
    if status in ("FILLED", "NEW", "PARTIALLY_FILLED"):
        print("✅ Order placed successfully!\n")
        logger.info("Order placed successfully — status: %s", status)
    else:
        print(f"⚠️  Order status: {status}\n")
        logger.warning("Order status is %s — may require attention.", status)

    return 0


if __name__ == "__main__":
    sys.exit(main())
