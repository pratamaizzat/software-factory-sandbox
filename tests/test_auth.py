from __future__ import annotations

import unittest
from unittest.mock import patch

from src.auth.tokens import is_admin, verify_token


class TestAuth(unittest.TestCase):
    def test_verify_token_matching_and_mismatch(self) -> None:
        self.assertTrue(verify_token("secret-123", "secret-123"))
        self.assertFalse(verify_token("secret-123", "other"))
        self.assertFalse(verify_token(" secret-123", "secret-123"))

    def test_verify_token_rejects_empty_and_whitespace_without_compare_digest(self) -> None:
        cases = [
            ("", ""),
            ("", "secret-123"),
            ("secret-123", ""),
            ("   ", "   "),
            ("\t\n", "\t\n"),
            ("   ", "secret-123"),
            ("secret-123", "   "),
        ]
        with patch("src.auth.tokens.hmac.compare_digest") as mock_compare:
            for token, expected in cases:
                with self.subTest(token=token, expected=expected):
                    self.assertFalse(verify_token(token, expected))
            mock_compare.assert_not_called()

    def test_is_admin(self) -> None:
        self.assertTrue(is_admin("admin"))
        self.assertFalse(is_admin("viewer"))


if __name__ == "__main__":
    unittest.main()
