from __future__ import annotations

import json
import unittest
from unittest.mock import patch

from src.app import count_items, dispatch_get, get_version, health, list_items


class TestApp(unittest.TestCase):
    def test_health_returns_ok(self) -> None:
        self.assertEqual(health(), {"status": "ok"})

    def test_get_version_returns_metadata(self) -> None:
        self.assertEqual(get_version(), {"version": "0.1.0", "status": "ok"})

    def test_list_items_returns_sample_entries(self) -> None:
        items = list_items()
        self.assertEqual(len(items), 2)
        self.assertEqual(items[0]["id"], "item-1")

    def test_count_items_matches_list_items(self) -> None:
        self.assertEqual(count_items(), {"count": 2})
        for size in (0, 3):
            with self.subTest(size=size):
                with patch("src.app.list_items", return_value=[{"id": "item"}] * size):
                    self.assertEqual(count_items(), {"count": size})

    def test_dispatch_get_items_count(self) -> None:
        status, ctype, body = dispatch_get("/items/count")
        self.assertEqual(status, 200)
        self.assertEqual(ctype, "application/json; charset=utf-8")
        self.assertEqual(json.loads(body.decode("utf-8")), {"count": 2})

    def test_dispatch_get_routes(self) -> None:
        status, ctype, body = dispatch_get("/health")
        self.assertEqual(status, 200)
        self.assertIn("application/json", ctype)
        self.assertEqual(json.loads(body.decode("utf-8")), {"status": "ok"})

        status, ctype, body = dispatch_get("/version")
        self.assertEqual(status, 200)
        self.assertEqual(ctype, "application/json; charset=utf-8")
        self.assertEqual(json.loads(body.decode("utf-8")), {"version": "0.1.0", "status": "ok"})

        status, _, body = dispatch_get("/items")
        self.assertEqual(status, 200)
        self.assertEqual(len(json.loads(body.decode("utf-8"))), 2)

        status, _, _ = dispatch_get("/missing")
        self.assertEqual(status, 404)


if __name__ == "__main__":
    unittest.main()
