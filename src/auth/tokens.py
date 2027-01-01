"""Token verification helpers."""

from __future__ import annotations

import hmac

MAX_TOKEN_LENGTH = 4096


def verify_token(token: str, expected: str) -> bool:
    """Compare bearer tokens in constant time, rejecting blank or oversized inputs."""
    if len(token) > MAX_TOKEN_LENGTH or len(expected) > MAX_TOKEN_LENGTH:
        return False
    if not token.strip() or not expected.strip():
        return False
    return hmac.compare_digest(token, expected)


def is_admin(role: str) -> bool:
    """Return True when role matches admin."""
    return role == "admin"
