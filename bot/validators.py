"""
Input validation for CLI arguments.

All validators raise ``ValueError`` with a human-readable message on failure.
"""

import re
from typing import Optional


# ── Symbol ──────────────────────────────────────────────────────────────

_SYMBOL_RE = re.compile(r"^[A-Z0-9]{2,20}$")


def validate_symbol(symbol: str) -> str:
    """
    Validate and normalise a trading symbol (e.g. ``BTCUSDT``).

    Rules:
      • Uppercased automatically.
      • Must be 2-20 alphanumeric characters.
    """
    symbol = symbol.strip().upper()
    if not _SYMBOL_RE.match(symbol):
        raise ValueError(
            f"Invalid symbol '{symbol}'. "
            "Expected 2-20 uppercase alphanumeric characters (e.g. BTCUSDT)."
        )
    return symbol


# ── Side ────────────────────────────────────────────────────────────────

_VALID_SIDES = {"BUY", "SELL"}


def validate_side(side: str) -> str:
    """Validate order side (BUY or SELL)."""
    side = side.strip().upper()
    if side not in _VALID_SIDES:
        raise ValueError(
            f"Invalid side '{side}'. Must be one of: {', '.join(sorted(_VALID_SIDES))}."
        )
    return side


# ── Order type ──────────────────────────────────────────────────────────

_VALID_ORDER_TYPES = {"MARKET", "LIMIT"}


def validate_order_type(order_type: str) -> str:
    """Validate order type (MARKET or LIMIT)."""
    order_type = order_type.strip().upper()
    if order_type not in _VALID_ORDER_TYPES:
        raise ValueError(
            f"Invalid order type '{order_type}'. "
            f"Must be one of: {', '.join(sorted(_VALID_ORDER_TYPES))}."
        )
    return order_type


# ── Quantity ────────────────────────────────────────────────────────────


def validate_quantity(quantity: str) -> float:
    """Validate quantity — must be a positive number."""
    try:
        qty = float(quantity)
    except (ValueError, TypeError):
        raise ValueError(f"Invalid quantity '{quantity}'. Must be a positive number.")
    if qty <= 0:
        raise ValueError(f"Quantity must be positive, got {qty}.")
    return qty


# ── Price ───────────────────────────────────────────────────────────────


def validate_price(price: Optional[str], order_type: str) -> Optional[float]:
    """
    Validate price.

    • Required for LIMIT orders.
    • Ignored (may be None) for MARKET orders.
    """
    if order_type == "MARKET":
        return None  # price is irrelevant for market orders

    if price is None:
        raise ValueError("Price is required for LIMIT orders.")

    try:
        p = float(price)
    except (ValueError, TypeError):
        raise ValueError(f"Invalid price '{price}'. Must be a positive number.")
    if p <= 0:
        raise ValueError(f"Price must be positive, got {p}.")
    return p
