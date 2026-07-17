#!/usr/bin/env python3
"""
Interactive CLI mode — guided prompts with real-time validation.

Run with:
    python interactive.py

This is the BONUS feature: an enhanced CLI UX with menus, prompts,
and inline validation messages.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from dotenv import load_dotenv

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


BANNER = r"""
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║   ⚡  Binance Futures Testnet Trading Bot  ⚡            ║
║                                                          ║
║   Interactive Mode — follow the prompts below            ║
║   Type 'q' at any prompt to quit                         ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝
"""


def _prompt(label: str, validator, *args) -> object:
    """Prompt the user with validation, looping until valid or 'q' to quit."""
    while True:
        raw = input(f"  {label}: ").strip()
        if raw.lower() == "q":
            print("\n  Goodbye! 👋\n")
            sys.exit(0)
        try:
            return validator(raw, *args) if args else validator(raw)
        except ValueError as exc:
            print(f"  ⚠️  {exc}\n")


def _prompt_choice(label: str, choices: list) -> str:
    """Display a numbered menu and return the chosen value."""
    print(f"\n  {label}:")
    for i, choice in enumerate(choices, 1):
        print(f"    [{i}] {choice}")
    while True:
        raw = input(f"  Select (1-{len(choices)}): ").strip()
        if raw.lower() == "q":
            print("\n  Goodbye! 👋\n")
            sys.exit(0)
        try:
            idx = int(raw)
            if 1 <= idx <= len(choices):
                return choices[idx - 1]
        except ValueError:
            pass
        print(f"  ⚠️  Please enter a number between 1 and {len(choices)}.\n")


def _confirm(summary: str) -> bool:
    """Ask user to confirm before placing the order."""
    print(f"\n{summary}\n")
    while True:
        raw = input("  Confirm order? (y/n): ").strip().lower()
        if raw in ("y", "yes"):
            return True
        if raw in ("n", "no", "q"):
            return False
        print("  ⚠️  Please enter 'y' or 'n'.\n")


def run_interactive():
    load_dotenv()
    logger = setup_logging(verbose=False)

    print(BANNER)

    # ── Gather inputs ───────────────────────────────────────────────────
    symbol = _prompt("Symbol (e.g. BTCUSDT)", validate_symbol)
    side = _prompt_choice("Order Side", ["BUY", "SELL"])
    order_type = _prompt_choice("Order Type", ["MARKET", "LIMIT"])
    quantity = _prompt("Quantity (e.g. 0.001)", validate_quantity)

    price = None
    if order_type == "LIMIT":
        price = _prompt("Limit Price", validate_price, "LIMIT")

    # ── Confirm ─────────────────────────────────────────────────────────
    summary = format_order_summary(symbol, side, order_type, quantity, price)
    if not _confirm(summary):
        print("  Order cancelled. 🚫\n")
        return

    # ── Place order ─────────────────────────────────────────────────────
    api_key = os.getenv("BINANCE_API_KEY", "")
    api_secret = os.getenv("BINANCE_API_SECRET", "")

    try:
        client = BinanceFuturesClient(api_key=api_key, api_secret=api_secret)
    except ValueError as exc:
        print(f"\n  ❌ Configuration Error: {exc}\n")
        return

    print("\n  📡 Placing order...")

    try:
        response = place_order(client, symbol, side, order_type, quantity, price)
    except BinanceAPIError as exc:
        print(f"\n  ❌ API Error: {exc}\n")
        return
    except BinanceNetworkError as exc:
        print(f"\n  ❌ Network Error: {exc}")
        print("  Please check your internet connection and try again.\n")
        return
    except Exception as exc:
        logger.exception("Unexpected error in interactive mode")
        print(f"\n  ❌ Unexpected Error: {exc}\n")
        return

    # ── Show result ─────────────────────────────────────────────────────
    resp_text = format_order_response(response)
    print(f"\n{resp_text}\n")

    status = response.get("status", "UNKNOWN")
    if status in ("FILLED", "NEW", "PARTIALLY_FILLED"):
        print("  ✅ Order placed successfully!\n")
    else:
        print(f"  ⚠️  Order status: {status}\n")

    # ── Ask to continue ─────────────────────────────────────────────────
    again = input("  Place another order? (y/n): ").strip().lower()
    if again in ("y", "yes"):
        run_interactive()
    else:
        print("\n  Thanks for trading! 👋\n")


if __name__ == "__main__":
    run_interactive()
