from __future__ import annotations

import unittest

from src.auth.tokens import is_admin, verify_token


class TestAuth(unittest.TestCase):
    def test_verify_token_matching_and_mismatch(self) -> None:
        self.assertTrue(verify_token("secret-123", "secret-123"))
        self.assertFalse(verify_token("secret-123", "other"))

    def test_is_admin(self) -> None:
        self.assertTrue(is_admin("admin"))
        self.assertFalse(is_admin("viewer"))


if __name__ == "__main__":
    unittest.main()
