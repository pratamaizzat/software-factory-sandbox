from __future__ import annotations

import pathlib
import unittest

WEB_DIR = pathlib.Path(__file__).resolve().parents[1] / "web"


class TestWebAssets(unittest.TestCase):
    def test_index_html_and_styles_exist(self) -> None:
        html = (WEB_DIR / "index.html").read_text(encoding="utf-8")
        css = (WEB_DIR / "styles.css").read_text(encoding="utf-8")
        self.assertIn("<h1>Service Status</h1>", html)
        self.assertIn("/styles.css", html)
        self.assertIn("--surface", css)


if __name__ == "__main__":
    unittest.main()
