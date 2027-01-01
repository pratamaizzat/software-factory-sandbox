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

    def test_status_badge_and_footer_note(self) -> None:
        html = (WEB_DIR / "index.html").read_text(encoding="utf-8")
        css = (WEB_DIR / "styles.css").read_text(encoding="utf-8")

        header_start = html.index('<header class="page-header">')
        header_end = html.index("</header>", header_start)
        header_html = html[header_start:header_end]
        self.assertIn('class="status-badge"', header_html)
        self.assertIn('role="status"', header_html)
        self.assertIn("Operational", header_html)

        main_start = html.index('<main class="container">')
        main_end = html.index("</main>", main_start)
        main_html = html[main_start:main_end]
        footer_pos = main_html.index('class="footer-note"')
        self.assertGreater(footer_pos, main_html.index("</section>"))
        self.assertIn("Updated automatically on refresh.", main_html[footer_pos:])

        self.assertIn(".status-badge {", css)
        self.assertIn("background: var(--accent-bg);", css)
        self.assertIn("color: var(--accent);", css)
        self.assertIn(".footer-note {", css)
        self.assertIn("color: var(--muted);", css)
        self.assertIn("flex-wrap: wrap;", css)

    def test_item_summary_directly_below_heading(self) -> None:
        html = (WEB_DIR / "index.html").read_text(encoding="utf-8")
        css = (WEB_DIR / "styles.css").read_text(encoding="utf-8")

        self.assertRegex(
            html,
            r'<h2 id="items-heading">Tracked Items</h2>\s*'
            r'<p class="item-summary">Tracking 2 items</p>\s*'
            r'<ul class="item-list">',
        )
        self.assertRegex(css, r"\.item-summary \{[^}]*color: var\(--muted\);[^}]*\}")


if __name__ == "__main__":
    unittest.main()
