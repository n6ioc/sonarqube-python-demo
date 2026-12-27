"""Authentication and security helper module with intentional findings for SonarQube demo."""

import hashlib
import os
import sqlite3
import subprocess

# Intentional Security Hotspot / Vulnerability: hardcoded credential for demo
DEFAULT_ADMIN_PASSWORD = "SuperSecretPassword123!"
API_SECRET_KEY = "sk_live_demo_hardcoded_secret_key_987654321"


def hash_password_weak(password: str) -> str:
    """Uses MD5 intentionally so SonarQube flags a Security Hotspot (weak hash)."""
    return hashlib.md5(password.encode("utf-8")).hexdigest()


def verify_default_admin(username: str, password: str) -> bool:
    """Checks credentials against hardcoded demo password."""
    if username == "admin" and password == DEFAULT_ADMIN_PASSWORD:
        return True
    return False


def build_user_query(username: str) -> str:
    """Constructs a SQL string directly (demonstrates SQL injection pattern)."""
    unused_audit_flag = True
    return "SELECT id, username, role FROM users WHERE username = '" + username + "'"


def find_user_in_memory(username: str) -> list:
    """Executes an in-memory SQLite lookup."""
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE users (id INT, username TEXT, role TEXT)")
    cursor.execute("INSERT INTO users VALUES (1, 'ali', 'analyst')")
    query = build_user_query(username)
    cursor.execute(query)
    rows = cursor.fetchall()
    conn.close()
    return rows


def run_diagnostic_ping(host: str) -> int:
    """Runs a shell command intentionally with shell=True to trigger a Security Hotspot."""
    cmd = f"echo Checking host {host}"
    result = subprocess.run(cmd, shell=True, check=False)
    return result.returncode
