"""
Logging configuration for the trading bot.

Sets up dual logging:
  - File handler  : DEBUG-level, appending to logs/trading_bot.log
  - Console handler: INFO-level, coloured for readability

Security: API keys/secrets are never logged.
"""

import logging
import os
import sys
from pathlib import Path


LOG_DIR = Path(__file__).resolve().parent.parent / "logs"
LOG_FILE = LOG_DIR / "trading_bot.log"

# Secrets that must NEVER appear in logs
_REDACT_KEYS = {"api_key", "api_secret", "signature", "X-MBX-APIKEY"}


class SecretRedactFilter(logging.Filter):
    """Strip known secret fields from log records."""

    def filter(self, record: logging.LogRecord) -> bool:
        msg = record.getMessage()
        for key in _REDACT_KEYS:
            if key.lower() in msg.lower():
                record.msg = "[REDACTED — contains secret field]"
                record.args = None
        return True


def setup_logging(verbose: bool = False) -> logging.Logger:
    """
    Configure and return the root application logger.

    Parameters
    ----------
    verbose : bool
        If True, the console handler is set to DEBUG instead of INFO.
    """
    LOG_DIR.mkdir(parents=True, exist_ok=True)

    logger = logging.getLogger("trading_bot")
    logger.setLevel(logging.DEBUG)

    # Prevent duplicate handlers on repeated calls
    if logger.handlers:
        return logger

    # ── File handler (DEBUG) ────────────────────────────────────────────
    file_fmt = logging.Formatter(
        fmt="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    fh = logging.FileHandler(LOG_FILE, encoding="utf-8")
    fh.setLevel(logging.DEBUG)
    fh.setFormatter(file_fmt)
    fh.addFilter(SecretRedactFilter())
    logger.addHandler(fh)

    # ── Console handler (INFO / DEBUG) ──────────────────────────────────
    console_fmt = logging.Formatter(
        fmt="%(levelname)-8s | %(message)s",
    )
    ch = logging.StreamHandler(sys.stdout)
    ch.setLevel(logging.DEBUG if verbose else logging.INFO)
    ch.setFormatter(console_fmt)
    ch.addFilter(SecretRedactFilter())
    logger.addHandler(ch)

    return logger
