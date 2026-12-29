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
            self.assertEqual(len(audit.PROBES), conn.return_value.request.call_count)
            self.assertIn("review", report["checks"]["html"])

    def test_agent_files(self):
        headers = Message()
        headers["Content-Type"] = "text/plain; charset=utf-8"
        valid = b"# Example\n\n> Summary\n\n## Pages\n- [Pricing](https://example.org/pricing): Terms"
        result = audit.inspect("/llms.txt", "text/markdown", 200, headers, valid)
        self.assertTrue(result["llms_index_candidate"])
        self.assertEqual(result["markdown_links"], 1)
        self.assertFalse(audit.inspect("/llms.txt", "text/markdown", 200, headers,
                                       b"<!DOCTYPE html><html>fallback</html>")["llms_index_candidate"])
        headers.replace_header("Content-Type", "text/html")
        self.assertFalse(audit.inspect("/llms.txt", "text/markdown", 200, headers, valid)
                         ["llms_index_candidate"])
        headers.replace_header("Content-Type", "application/json")
        self.assertTrue(audit.inspect("/.well-known/agent-skills/index.json", "application/json",
                                      200, headers, b'{"skills": []}')["shape_candidate"])
        self.assertFalse(audit.inspect("/.well-known/agent-card.json", "application/json",
                                       200, headers, b'{"skills": []}')["shape_candidate"])
        self.assertFalse(audit.inspect("/.well-known/agent-card.json", "application/json",
                                       200, headers, b'not-json')["shape_candidate"])

    def test_raw_body_and_links(self):
        headers = Message()
        headers["Content-Type"] = "text/html"
        body = b'<html><head><title>Example</title><link rel="alternate" type="text/markdown" href="/index.md"><link rel="describedby" href="/llms.txt"></head><body><div id="root"></div><script>Lots of code here</script></body></html>'
        result = audit.inspect("/", "text/html", 200, headers, body)
        self.assertEqual(result["body_words"], 0)
        self.assertEqual(result["markdown_alternate_links"], 1)
        self.assertEqual(result["describedby_links"], 1)
        visible = audit.inspect("/", "text/html", 200, headers,
                                b"<html><body><h1>Real heading</h1><a href='/pricing'>Pricing</a></body></html>")
        self.assertEqual(visible["body_words"], 3)
        self.assertEqual(visible["body_headings"], 1)
        self.assertEqual(visible["body_links"], 1)

    def test_provider_policy(self):
        body = "User-agent: *\nDisallow: /\nUser-agent: OAI-SearchBot\nAllow: /\nDisallow: /*.txt$\nAllow: /llms.txt$\nUser-agent: GPTBot\nDisallow: /\nUser-agent: GPTBot\nAllow: /llms.txt\n"
        result = audit.provider_policy(body)
        self.assertEqual(result["OAI-SearchBot"]["homepage"]["indication"], "allowed")
        self.assertEqual(result["OAI-SearchBot"]["llms_txt"]["indication"], "allowed")
        self.assertEqual(result["GPTBot"]["homepage"]["indication"], "disallowed")
        self.assertEqual(result["GPTBot"]["llms_txt"]["indication"], "allowed")
        self.assertEqual(result["Claude-SearchBot"]["homepage"]["indication"], "disallowed")
        self.assertEqual(result["Grok"]["status"], "untested")
        self.assertEqual(audit.robots_indication(audit.robots_groups("User-agent: *\nDisallow: /%2F"), "GPTBot", "/")["indication"], "review")
        self.assertEqual(audit.robots_indication(audit.robots_groups("User-agent: *\nDisallow: /*.txt$"), "GPTBot", "/llms.txt")["indication"], "disallowed")

    def test_dag(self):
        graph = json.loads((skill / "references/dag.json").read_text())
        order = list(TopologicalSorter(graph).static_order())
        self.assertEqual(set(graph), set(order))
        self.assertLess(order.index("local_tests"), order.index("release"))
        self.assertLess(order.index("blind"), order.index("patch"))
