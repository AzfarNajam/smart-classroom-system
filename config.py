"""Loads passwords and settings from config.ini.

config.ini stays on your own PC: it is listed in .gitignore.
"""
import configparser
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

_parser = configparser.ConfigParser(interpolation=None)
if not _parser.read(BASE_DIR / "config.ini", encoding="utf-8"):
    raise SystemExit("config.ini not found. Copy config.example.ini to config.ini and fill it in.")


def _get(section, key, allow_blank=False):
    value = _parser.get(section, key, fallback="").strip()
    if value == "CHANGE_ME" or (not value and not allow_blank):
        raise SystemExit(f"config.ini: fill in '{key}' under [{section}].")
    return value


SECURITY_KEY = _get("app", "security_key")
ADMIN_PASSWORD = _get("app", "admin_password")

DB_CONFIG = {
    'host': _get("database", "host"),
    'user': _get("database", "user"),
    'password': _get("database", "password", allow_blank=True),
    'database': _get("database", "database"),
}

SMTP_HOST = _get("email", "host")
SMTP_PORT = int(_get("email", "port"))
SMTP_USER = _get("email", "user")
SMTP_PASSWORD = _get("email", "password")
