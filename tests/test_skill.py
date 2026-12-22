import json
import sys
import unittest
from email.message import Message
from graphlib import TopologicalSorter
from pathlib import Path
from unittest.mock import patch

skill = Path(__file__).resolve().parents[1] / "skills/whythen-agent-ready"
sys.path.insert(0, str(skill / "scripts"))
import audit


class Checks(unittest.TestCase):
    def test_negotiation(self):
        headers = Message()
        headers["Content-Type"] = "text/markdown; charset=utf-8"
        headers["Vary"] = "Origin"
        headers["Vary"] = "Encoding, ACCEPT"
        for body, ok in [(b"# Product", True), (b" ", False), (b"<html>Oops</html>", False)]:
            result = audit.inspect("/", "text/markdown", 200, headers, body)
            self.assertEqual(ok, result["representation_candidate"])
            self.assertTrue(result["vary_accept"])
        headers.replace_header("Content-Type", "text/html")
        result = audit.inspect("/", "text/markdown", 200, headers, b"<html></html>")
        self.assertFalse(result["representation_candidate"])

    def test_schema(self):
        headers = Message()
        headers["Content-Type"] = "text/html"
        result = audit.inspect("/", "text/html", 200, headers,
                               b'<html><script type="application/ld+json">{</script></html>')
        self.assertFalse(result["vary_accept"])
        self.assertEqual(["invalid"], result["json_ld"])

    def test_untrusted_urls(self):
        for url in ["http://example.org", "https://a:b@example.org", "https://example.org/admin",
                    "https://example.org:9999", "https://example.org/?secret=1"]:
            with self.assertRaises(ValueError):
                audit.target(url)
        with patch("socket.getaddrinfo", return_value=[(0,0,0,0,("127.0.0.1",443))]):
            with self.assertRaises(ValueError):
                audit.audit("https://example.org")

    def test_no_redirect(self):
        with patch.object(audit, "resolve", return_value="1.1.1.1"), patch.object(audit, "PublicConnection") as conn:
            response = conn.return_value.getresponse.return_value
            response.status, response.headers = 302, Message()
            response.headers["Location"] = "http://localhost/"
            response.read.return_value = b""
            report = audit.audit("https://example.org")
            self.assertEqual(4, conn.return_value.request.call_count)
            self.assertIn("review", report["checks"]["html"])

    def test_dag(self):
        graph = json.loads((skill / "references/dag.json").read_text())
        order = list(TopologicalSorter(graph).static_order())
        self.assertEqual(set(graph), set(order))
        self.assertLess(order.index("local_tests"), order.index("release"))
        self.assertLess(order.index("blind"), order.index("patch"))
