import json
import tempfile
import unittest
import sys
from pathlib import Path
from email.message import Message
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"skills/whythen-agent-ready/scripts"))
import audit
from framework import assess, read_lighthouse, PROFILES

class FrameworkTests(unittest.TestCase):
    def test_optional_and_unknown(self):
        report=assess({"llms":{"status":404},"sitemap":{"status":200,"sitemap_root":False}},"ecommerce")
        findings={x["id"]:x for x in report["findings"]}
        self.assertEqual("optional_absent",findings["llms"]["state"])
        self.assertEqual("finding",findings["sitemap"]["state"])
        self.assertEqual("untested",findings["commerce_feeds"]["state"])
        self.assertTrue(all(x["level"] is None for x in report["maturity"].values()))
    def test_profile_and_route_boundaries(self):
        with patch.object(audit,"resolve",return_value="1.1.1.1"):
            for path in ("/../private","//other.example","/test?secret=1","/test%2Ffoo"):
                with self.assertRaises(ValueError):
                    audit.audit("https://example.com/",pages=[path])
        self.assertIn("sports-technology",PROFILES)
    def test_same_shell_and_schema(self):
        headers=Message(); headers["Content-Type"]="text/html"
        body=b'<html><head><link rel="canonical" href="https://example.com/"><script type="application/ld+json">{"@type":"SoftwareApplication","offers":{"price":"0"}}</script></head><body></body></html>'
        h=audit.inspect("/","text/html",200,headers,body)
        page=audit.inspect("/pricing","text/html",200,headers,body)
        self.assertEqual(h["sha256"],page["sha256"])
        self.assertEqual(h["schema_summary"][0]["offers"]["price"],"0")
        f={x["id"]:x for x in assess({"html":h,"page:/pricing":page})["findings"]}
        self.assertEqual("review",f["page:/pricing"]["state"])
        self.assertEqual("finding",f["raw_html"]["state"])
    def test_lighthouse_origin_bound(self):
        report={"requestedUrl":"https://example.com/","finalDisplayedUrl":"https://example.com/","categories":{"accessibility":{"score":0.9}}}
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"report.json";p.write_text(json.dumps(report))
            self.assertFalse(read_lighthouse(p,"https://example.com/")["agentic_category_present"])
            with self.assertRaises(ValueError):read_lighthouse(p,"https://other.example/")
    def test_optional_metadata(self):
        headers=Message();headers["Content-Type"]="application/json"
        self.assertTrue(audit.inspect("/openapi.json","application/json",200,headers,b'{"openapi":"3.1.0","paths":{}}')["shape_candidate"])
