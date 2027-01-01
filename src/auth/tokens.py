"""Token verification helpers."""

from __future__ import annotations

import hmac


def verify_token(token: str, expected: str) -> bool:
    """Compare bearer tokens in constant time, rejecting empty or blank inputs."""
    if not token.strip() or not expected.strip():
        return False
    return hmac.compare_digest(token, expected)


def is_admin(role: str) -> bool:
    """Return True when role matches admin."""
    return role == "admin"
