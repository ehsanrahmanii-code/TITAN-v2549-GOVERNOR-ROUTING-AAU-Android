#!/usr/bin/env python3
"""TITAN runner."""
from app.web.app import app
from app.config import HOST, PORT, VERSION

if __name__ == "__main__":
    print(f"TITAN {VERSION} on {HOST}:{PORT}")
    from waitress import serve
    serve(app, host=HOST, port=PORT, threads=4)
