"""Application entry point for Smart Expense Tracker with DFA."""

from __future__ import annotations

import os

from app import create_app

app = create_app()


if __name__ == "__main__":
    default_host = "0.0.0.0" if os.environ.get("RENDER") else "127.0.0.1"
    host = os.environ.get("HOST", default_host)
    port = int(os.environ.get("PORT", "5000"))
    debug = app.config.get("DEBUG", True)
    app.run(host=host, port=port, debug=debug)
