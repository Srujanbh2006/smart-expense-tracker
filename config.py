"""Application configuration classes for Smart Expense Tracker with DFA."""

from __future__ import annotations

import os
from pathlib import Path
import secrets

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")


def _resolve_database_path() -> str:
    raw = os.environ.get("DATABASE_PATH", "").strip()
    if not raw:
        return str((BASE_DIR / "instance" / "expense_tracker.db").resolve())
    p = Path(raw)
    if p.is_absolute():
        return str(p.resolve())
    return str((BASE_DIR / p).resolve())


class BaseConfig:
    """Shared base configuration."""

    APP_NAME = "Smart Expense Tracker with DFA"
    SECRET_KEY = os.environ.get("SECRET_KEY") or secrets.token_hex(32)
    BASE_DIR = BASE_DIR
    INSTANCE_DIR = BASE_DIR / "instance"
    DATABASE_PATH = _resolve_database_path()
    JSON_SORT_KEYS = False
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    AUTO_SEED_DEMO = True


class DevelopmentConfig(BaseConfig):
    """Development configuration."""

    DEBUG = True
    TESTING = False


class TestingConfig(BaseConfig):
    """Test suite configuration."""

    DEBUG = False
    TESTING = True
    AUTO_SEED_DEMO = False
    DATABASE_PATH = str((BASE_DIR / "instance" / "test_expense_tracker.db").resolve())


class ProductionConfig(BaseConfig):
    """Production configuration."""

    DEBUG = False
    TESTING = False
    SESSION_COOKIE_SECURE = True
    PREFERRED_URL_SCHEME = "https"


CONFIG_MAP = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}


def get_config(config_name: str | None = None) -> type[BaseConfig]:
    """Resolve configuration class by environment name."""
    name = (config_name or os.environ.get("FLASK_ENV") or "development").lower()
    return CONFIG_MAP.get(name, DevelopmentConfig)
