"""
Order placement logic — the bridge between validated CLI input and the
low-level Binance client.

This module:
  • Builds the correct parameter dict for each order type.
  • Delegates to ``BinanceFuturesClient.place_order()``.
  • Formats the response for human-readable display.
"""

import logging
from typing import Any, Dict, Optional

from bot.client import BinanceFuturesClient

logger = logging.getLogger("trading_bot.orders")


def build_order_params(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: Optional[float] = None,
) -> Dict[str, Any]:
    """
    Build the API parameter dict for an order.

    Returns a dict ready to be unpacked into ``client.place_order(**params)``.
    """
    params: Dict[str, Any] = {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity,
    }

    if order_type == "LIMIT":
        params["price"] = price
        params["timeInForce"] = "GTC"  # Good-Till-Cancel (standard default)

    return params


def place_order(
    client: BinanceFuturesClient,
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: Optional[float] = None,
) -> Dict[str, Any]:
    """
    Place an order and return the raw API response dict.

    Parameters are assumed to be already validated.
    """
    params = build_order_params(symbol, side, order_type, quantity, price)
    logger.info("Order params built: %s", params)
    response = client.place_order(**params)
    logger.info("Order response: %s", response)
    return response


def format_order_summary(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: Optional[float] = None,
) -> str:
    """Return a human-readable summary of the order *request*."""
    lines = [
        "╔══════════════════════════════════════════╗",
        "║           ORDER REQUEST SUMMARY          ║",
        "╠══════════════════════════════════════════╣",
        f"║  Symbol     : {symbol:<26} ║",
        f"║  Side       : {side:<26} ║",
        f"║  Type       : {order_type:<26} ║",
        f"║  Quantity   : {str(quantity):<26} ║",
    ]
    if order_type == "LIMIT" and price is not None:
        lines.append(f"║  Price      : {str(price):<26} ║")
    lines.append("╚══════════════════════════════════════════╝")
    return "\n".join(lines)


def format_order_response(response: Dict[str, Any]) -> str:
    """
    Return a human-readable summary of the order *response*.

    Extracts: orderId, status, executedQty, avgPrice (cumQuote / executedQty).
    """
    order_id = response.get("orderId", "N/A")
    status = response.get("status", "N/A")
    executed_qty = response.get("executedQty", "0")
    cum_quote = response.get("cumQuote", "0")
    avg_price = response.get("avgPrice", "0")

    # Compute average price if not directly provided or is zero
    if avg_price in ("0", "0.00000000", 0, None):
        try:
            eq = float(executed_qty)
            cq = float(cum_quote)
            avg_price = f"{cq / eq:.8f}" if eq > 0 else "N/A"
        except (ValueError, ZeroDivisionError):
            avg_price = "N/A"

    lines = [
        "╔══════════════════════════════════════════╗",
        "║           ORDER RESPONSE DETAILS         ║",
        "╠══════════════════════════════════════════╣",
        f"║  Order ID   : {str(order_id):<26} ║",
        f"║  Status     : {str(status):<26} ║",
        f"║  Executed   : {str(executed_qty):<26} ║",
        f"║  Avg Price  : {str(avg_price):<26} ║",
        "╚══════════════════════════════════════════╝",
    ]
    return "\n".join(lines)
