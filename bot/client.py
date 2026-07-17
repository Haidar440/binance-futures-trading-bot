"""
Binance Futures Testnet — low-level REST client.

Responsibilities:
  • HMAC-SHA256 request signing
  • Authenticated POST/GET helpers
  • Centralised error handling for HTTP + API-level errors

This module knows nothing about CLIs, order types, or validation.
"""

import hashlib
import hmac
import logging
import time
from typing import Any, Dict, Optional
from urllib.parse import urlencode

import requests

logger = logging.getLogger("trading_bot.client")

BASE_URL = "https://testnet.binancefuture.com"

# ── Custom exceptions ───────────────────────────────────────────────────


class BinanceAPIError(Exception):
    """Raised when the Binance API returns a non-2xx or error JSON."""

    def __init__(self, status_code: int, code: int, message: str):
        self.status_code = status_code
        self.code = code
        self.message = message
        super().__init__(f"Binance API error {code}: {message} (HTTP {status_code})")


class BinanceNetworkError(Exception):
    """Raised on connection / timeout / DNS failures."""

    def __init__(self, original: Exception):
        self.original = original
        super().__init__(f"Network error: {original}")


# ── Client ──────────────────────────────────────────────────────────────


class BinanceFuturesClient:
    """
    Thin wrapper around Binance Futures Testnet REST API (USDT-M).

    Parameters
    ----------
    api_key : str
        Binance Testnet API key.
    api_secret : str
        Binance Testnet API secret.
    base_url : str
        Override for the base URL (useful for mocking).
    timeout : int
        HTTP request timeout in seconds.
    """

    def __init__(
        self,
        api_key: str,
        api_secret: str,
        base_url: str = BASE_URL,
        timeout: int = 10,
    ):
        if not api_key or not api_secret:
            raise ValueError(
                "API key and secret are required. "
                "Set BINANCE_API_KEY and BINANCE_API_SECRET env vars or .env file."
            )
        self._api_key = api_key
        self._api_secret = api_secret
        self._base_url = base_url.rstrip("/")
        self._timeout = timeout
        self._session = requests.Session()
        self._session.headers.update({"X-MBX-APIKEY": self._api_key})

    # ── Signing ─────────────────────────────────────────────────────────

    def _sign(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """Add timestamp + HMAC-SHA256 signature to *params* (in-place)."""
        params["timestamp"] = int(time.time() * 1000)
        query_string = urlencode(params)
        signature = hmac.new(
            self._api_secret.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256,
        ).hexdigest()
        params["signature"] = signature
        return params

    # ── HTTP helpers ────────────────────────────────────────────────────

    def _request(
        self,
        method: str,
        path: str,
        params: Optional[Dict[str, Any]] = None,
        signed: bool = True,
    ) -> Dict[str, Any]:
        """
        Send an HTTP request and return the parsed JSON body.

        Raises
        ------
        BinanceAPIError   – on API-level errors (4xx / 5xx with error JSON).
        BinanceNetworkError – on connection / timeout failures.
        """
        params = params or {}
        if signed:
            self._sign(params)

        url = f"{self._base_url}{path}"
        logger.debug("REQUEST  %s %s params=%s", method, path, {
            k: v for k, v in params.items() if k not in ("signature",)
        })

        try:
            resp = self._session.request(
                method, url, params=params, timeout=self._timeout
            )
        except requests.exceptions.ConnectionError as exc:
            logger.error("Connection failed: %s", exc)
            raise BinanceNetworkError(exc) from exc
        except requests.exceptions.Timeout as exc:
            logger.error("Request timed out: %s", exc)
            raise BinanceNetworkError(exc) from exc
        except requests.exceptions.RequestException as exc:
            logger.error("Unexpected request error: %s", exc)
            raise BinanceNetworkError(exc) from exc

        # Parse response
        try:
            data = resp.json()
        except ValueError:
            logger.error("Non-JSON response (%s): %s", resp.status_code, resp.text[:500])
            raise BinanceAPIError(resp.status_code, -1, "Non-JSON response from server")

        logger.debug("RESPONSE %s %s → %s %s", method, path, resp.status_code, data)

        # Binance error JSON: {"code": -XXXX, "msg": "..."}
        if resp.status_code >= 400 or ("code" in data and data.get("code", 0) < 0):
            code = data.get("code", resp.status_code)
            msg = data.get("msg", resp.text[:200])
            logger.error("API error %s: %s (HTTP %s)", code, msg, resp.status_code)
            raise BinanceAPIError(resp.status_code, code, msg)

        return data

    # ── Public API methods ──────────────────────────────────────────────

    def place_order(self, **kwargs) -> Dict[str, Any]:
        """
        Place a new order on Binance Futures Testnet.

        Keyword arguments are passed directly as API parameters
        (symbol, side, type, quantity, price, timeInForce, …).

        Returns the full order-response dict from the API.
        """
        logger.info(
            "Placing order: symbol=%s side=%s type=%s qty=%s",
            kwargs.get("symbol"),
            kwargs.get("side"),
            kwargs.get("type"),
            kwargs.get("quantity"),
        )
        return self._request("POST", "/fapi/v1/order", params=kwargs)

    def get_exchange_info(self) -> Dict[str, Any]:
        """Fetch exchange information (symbols, filters, etc.)."""
        return self._request("GET", "/fapi/v1/exchangeInfo", signed=False)

    def ping(self) -> bool:
        """Health-check — returns True if testnet is reachable."""
        try:
            self._request("GET", "/fapi/v1/ping", signed=False)
            return True
        except (BinanceAPIError, BinanceNetworkError):
            return False
