import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []
        self.ids = []
        self.links = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags.append((tag, attrs))
        if "id" in attrs:
            self.ids.append(attrs["id"])
        for key in ("href", "src"):
            if key in attrs:
                self.links.append(attrs[key])

class PortfolioTests(unittest.TestCase):
    def setUp(self):
        self.html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.page = Page()
        self.page.feed(self.html)

    def test_no_sensitive_forms(self):
        self.assertFalse(any(tag in {"form", "input", "textarea"} for tag, _ in self.page.tags))
        self.assertFalse(any(tag == "script" for tag, _ in self.page.tags))

    def test_no_fake_success_handlers(self):
        js = (ROOT / "js/main.js").read_text(encoding="utf-8")
        self.assertNotIn("alert(", js)
        self.assertNotIn("addEventListener(", js)

    def test_links_and_assets(self):
        self.assertEqual(len(self.page.ids), len(set(self.page.ids)))
        for link in self.page.links:
            url = urlsplit(link)
            if url.scheme:
                self.assertEqual(url.scheme, "https")
            elif link.startswith("#"):
                self.assertIn(url.fragment, self.page.ids)
            else:
                self.assertTrue((ROOT / url.path).is_file(), link)

    def test_accessibility_basics(self):
        self.assertTrue(any(tag == "html" and attrs.get("lang") == "en" for tag, attrs in self.page.tags))
        self.assertTrue(any(tag == "meta" and attrs.get("name") == "viewport" for tag, attrs in self.page.tags))
        self.assertEqual(sum(tag == "h1" for tag, _ in self.page.tags), 1)
        self.assertTrue(any(tag == "main" for tag, _ in self.page.tags))

if __name__ == "__main__":
    unittest.main()
