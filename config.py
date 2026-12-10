"""Application configuration classes for Smart Expense Tracker with DFA."""

from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")


class BaseConfig:
    """Shared base configuration."""

    APP_NAME = "Smart Expense Tracker with DFA"
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-smart-expense-dfa-secret-key-change-in-prod")
    BASE_DIR = BASE_DIR
    INSTANCE_DIR = BASE_DIR / "instance"
    DATABASE_PATH = str(
        Path(os.environ.get("DATABASE_PATH", str(INSTANCE_DIR / "expense_tracker.db"))).resolve()
        if os.path.isabs(os.environ.get("DATABASE_PATH", ""))
        else (BASE_DIR / os.environ.get("DATABASE_PATH", "instance/expense_tracker.db")).resolve()
    )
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


CONFIG_MAP = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}


def get_config(config_name: str | None = None) -> type[BaseConfig]:
    """Resolve configuration class by environment name."""
    name = (config_name or os.environ.get("FLASK_ENV") or "development").lower()
    return CONFIG_MAP.get(name, DevelopmentConfig)
