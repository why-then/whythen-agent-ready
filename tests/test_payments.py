import base64
import json
import unittest
import sys
from pathlib import Path
from email.message import Message
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"skills/whythen-agent-ready/scripts"))
import audit
from payments import inspect_payment
from framework import assess
from report import markdown

class PaymentsTests(unittest.TestCase):
    def challenge(self):
        return {"x402Version":2,"resource":{"url":"https://example.org/paid"},
                "accepts":[{"scheme":"exact","network":"eip155:84532","asset":"USDC","amount":"100","payTo":"example","maxTimeoutSeconds":60}]}
    def headers(self,obj):
        h=Message();h["Content-Type"]="application/json";h["PAYMENT-REQUIRED"]=base64.b64encode(json.dumps(obj).encode()).decode();return h
    def test_v2_and_malformed(self):
        obj=self.challenge()
        self.assertEqual("challenge_candidate",inspect_payment(402,self.headers(obj),b"")["state"])
        obj["accepts"][0]["amount"]="1.2"
        self.assertEqual("malformed_or_unrecognized_402",inspect_payment(402,self.headers(obj),b"")["state"])
    def test_v1(self):
        obj=self.challenge();obj["x402Version"]=1
        item=obj["accepts"][0];item["maxAmountRequired"]=item.pop("amount")
        h=Message();h["Content-Type"]="application/json"
        self.assertEqual(1,inspect_payment(402,h,json.dumps(obj).encode())["version"])
    def test_http_no_payment_retry(self):
        with patch.object(audit,"resolve",return_value="1.1.1.1"),patch.object(audit,"PublicConnection") as c:
            r=c.return_value.getresponse.return_value
            r.status=402;r.headers=self.headers(self.challenge());r.read.return_value=b""
            out=audit.audit("https://example.org/",payment_paths=["/paid"])
            calls=c.return_value.request.call_args_list
            self.assertEqual(len(audit.PROBES)+1,len(calls))
            for call in calls:
                self.assertEqual("GET",call.args[0])
                self.assertNotIn("PAYMENT-SIGNATURE",call.kwargs["headers"])
            self.assertEqual("challenge_candidate",out["checks"]["payment:/paid"]["payment"]["state"])
    def test_report_and_unknown(self):
        r=assess({"html":{"status":200}},"startup")
        self.assertIn("transact",r["maturity"])
        f={x["id"]:x for x in r["findings"]}
        self.assertEqual("untested",f["x402"]["state"])
        text=markdown({"origin":"https://example.org/","utc":"2026","framework":r,"checks":{}})
        self.assertIn("Transact",text)
        self.assertIn("30/60/90-day",text)
