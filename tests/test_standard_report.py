import copy
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"skills/whythen-agent-ready/scripts"))
import standard_report as sr
from framework import assess

class ReportTests(unittest.TestCase):
    def setUp(self):
        self.raw={"schema_version":4,"origin":"https://example.com/","utc":"2026-12-29T17:00:00+00:00","checks":{"robots":{"status":200,"media_type":"text/plain"},"sitemap":{"status":200,"sitemap_root":False},"llms":{"status":404}}}
        self.raw["framework"]=assess(self.raw["checks"],"startup")
        self.r=sr.normalize(self.raw)
    def test_unknown_and_optional(self):
        self.assertIsNone(self.r["metrics"]["dimensions"]["transact"]["pass_rate"])
        self.assertEqual(1,self.r["metrics"]["overall"]["counts"]["optional_absent"])
        self.assertEqual(14,len(self.r["sections"]))
        self.assertEqual(12,len(self.r["area_metrics"]))
        self.assertEqual(12,len(self.r["providers"]))
        ET.fromstring(sr.radar(self.r))
    def test_validation_detects_tampered_metrics(self):
        bad=copy.deepcopy(self.r);bad["metrics"]["overall"]["coverage"]=99
        with self.assertRaises(ValueError):sr.validate(bad)
    def test_manual_scope_and_override(self):
        m={"origin":"https://example.com/","profile":"startup","audit_utc":self.raw["utc"],"findings":[]}
        bad={**m,"audit_utc":"2000-01-01T00:00:00+00:00"}
        with self.assertRaises(ValueError):sr.normalize(self.raw,bad)
        m["findings"]=[next(f for f in self.r["findings"] if f["id"]=="sitemap")]
        with self.assertRaises(ValueError):sr.normalize(self.raw,m)
    def test_duplicate_manual(self):
        m={"origin":"https://example.com/","profile":"startup","audit_utc":self.raw["utc"],"findings":[]}
        f=next(f for f in self.r["findings"] if f["status"]=="untested")
        m["findings"]=[f,f]
        with self.assertRaises(ValueError):sr.normalize(self.raw,m)
    def test_enrichment_no_status_override(self):
        m={"origin":"https://example.com/","profile":"startup","audit_utc":self.raw["utc"],"ticket_enrichment":{"sitemap":{"status":"pass"}}}
        with self.assertRaises(ValueError):sr.normalize(self.raw,m)
    def test_compare_and_export(self):
        r=sr.normalize(self.raw,previous=self.r)
        self.assertEqual(len(r["findings"]),len(r["comparison"]["matched"]))
        with tempfile.TemporaryDirectory() as temp:
            sr.export(r,temp);p=Path(temp)
            self.assertEqual({"assessment.json","assessment.md","radar.svg","dashboard.html","backlog.csv"},set(x.name for x in p.iterdir()))
            sr.validate(sr.load(p/"assessment.json"))
            self.assertIn("Evidence coverage",(p/"dashboard.html").read_text())
    def test_html_escaped(self):
        self.r["business"]["name"]="<script>alert(1)</script>"
        self.assertNotIn("<script>",sr.render_html(self.r))

    def test_provider_states_and_legacy(self):
        from scorecards import provider_rows
        p=provider_rows([])[0]
        p.update(status="incomplete",candidates=["Example"],target_rank=1)
        with self.assertRaises(ValueError):provider_rows([p])
        p.update(target_rank=None,notes="Response interrupted")
        m={"origin":"https://example.com/","profile":"startup","audit_utc":self.raw["utc"],"provider_runs":[p]}
        r=sr.normalize(self.raw,m)
        self.assertEqual("review",next(x["status"] for x in r["findings"] if x["id"]=="provider:ChatGPT"))
        bad=copy.deepcopy(r);bad["protocols"][0]["status"]="pass"
        with self.assertRaises(ValueError):sr.validate(bad)
        old=Path(__file__).resolve().parents[1]/"examples/performace-readiness-v5-2026-12-29/assessment.json"
        sr.validate(sr.load(old))
