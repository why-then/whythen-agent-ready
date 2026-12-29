import sys,json,tempfile,unittest,copy
from pathlib import Path
from unittest.mock import patch,MagicMock
import xml.etree.ElementTree as ET
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"skills/whythen-agent-ready/scripts"))
from framework import assess
from protocol_verify import verify, mcp_list, STAGES, SPECS
import multi_origin as mo

class MultiOriginTests(unittest.TestCase):
    def raw(self,origin):
        checks={"html":{"status":200,"media_type":"text/html","body_words":0},"sitemap":{"status":404},"llms":{"status":200,"media_type":"text/html"},"mcp_conventional":{"status":404,"media_type":"application/json"}}
        return dict(origin=origin,utc="2026-12-29T00:00:00+00:00",schema_version=5,checks=checks,framework=assess(checks,"general"))
    def test_all_protocols_and_stages(self):
        p=verify(self.raw("https://example.com/"))
        self.assertEqual(list(SPECS),[v["protocol"] for v in p])
        self.assertTrue(all(set(v["stages"])==set(STAGES) for v in p))
        m=next(v for v in p if v["protocol"]=="MCP")
        self.assertEqual("not_discovered",m["stages"]["discovery"]["outcome"])
        self.assertEqual("blocked",m["stages"]["functionality"]["outcome"])
    def test_evidence_requires_sandbox(self):
        r=self.raw("https://example.com/")
        x=dict(origin=r["origin"],protocol="ACP",stage="end_to_end",outcome="verified",source="fixture",observed_at=r["utc"],detail="test",mode="public_inspection")
        with self.assertRaises(ValueError):verify(r,[x])
        x["mode"]="authorized_sandbox";verify(r,[x])
        x["origin"]="https://other.example/"; 
        with self.assertRaises(ValueError):verify(r,[x])
    def test_role_and_validation(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp); (p/"a.json").write_text(json.dumps(self.raw("https://example.com/")));(p/"b.json").write_text(json.dumps(self.raw("https://api.example.com/")))
            cfg={"name":"Example","origins":[dict(origin="https://example.com/",role="website",raw="a.json"),dict(origin="https://api.example.com/",role="api",raw="b.json")]}
            r=mo.build(cfg,p);mo.validate_report(r)
            self.assertEqual(8,r["summary"]["http_probes"]);self.assertIn("sitemap",r["origins"][1]["excluded_role_findings"])
            self.assertEqual(12,len(r["providers"]));ET.fromstring(mo.chart(r));mo.export(r,p/"out")
            invalid=copy.deepcopy(r);invalid["summary"]["http_probes"]=1
            with self.assertRaises(ValueError):mo.validate_report(invalid)
            cfg["origins"][1]["origin"]="https://example.com/"
            with self.assertRaises(ValueError):mo.build(cfg,p)
    def test_mcp_no_legacy_or_unsafe_path(self):
        with self.assertRaises(ValueError):mcp_list("https://example.com/","/mcp","2025-11-25")
        with self.assertRaises(ValueError):mcp_list("https://example.com/","//elsewhere/mcp","2026-07-28")
    @patch("protocol_verify.resolve",return_value="203.0.113.10")
    @patch("protocol_verify.PublicConnection")
    def test_mcp_list_only(self,conn,_):
        c=conn.return_value;r=c.getresponse.return_value;r.status=200;r.headers.get_content_type.return_value="application/json";r.read.return_value=json.dumps({"jsonrpc":"2.0","id":1,"result":{"tools":[{"name":"example","inputSchema":{"type":"object"}}]}}).encode()
        v=mcp_list("https://example.com/","/mcp","2026-07-28")
        self.assertEqual("verified",v["outcome"]);self.assertEqual("tools/list",json.loads(c.request.call_args.kwargs["body"])["method"]);self.assertEqual(1,c.request.call_count)
