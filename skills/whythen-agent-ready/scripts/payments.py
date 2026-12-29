"""Read-only x402 challenge recognition. Never signs, pays, retries or calls a facilitator."""
import base64
import binascii
import json
import re
from urllib.parse import urlsplit

MAX_CHALLENGE = 65536

def inspect_payment(status, headers, body):
    marker = headers.get_all("PAYMENT-REQUIRED", [])
    result = {"http_status": status, "challenge_header_present": bool(marker),
              "state": "not_observed", "verified_payment": False,
              "note": "Only an unsigned public response was inspected; no payment attempted."}
    if status != 402:
        if marker:
            result["state"] = "review"
        return result
    result["state"] = "unrecognized_402"
    try:
        if marker:
            if len(marker) != 1 or len(marker[0]) > MAX_CHALLENGE:
                raise ValueError("invalid header length/count")
            obj = json.loads(base64.b64decode(marker[0], validate=True))
            version = 2
        else:
            if len(body) > MAX_CHALLENGE or headers.get_content_type() != "application/json":
                return result
            obj = json.loads(body)
            version = 1
        if not isinstance(obj, dict) or type(obj.get("x402Version")) is not int or obj["x402Version"] != version:
            raise ValueError("invalid version")
        accepts = obj.get("accepts")
        if not isinstance(accepts, list) or not 1 <= len(accepts) <= 100:
            raise ValueError("invalid accepts")
        if version == 2:
            resource = obj.get("resource")
            if not isinstance(resource, dict) or not isinstance(resource.get("url"),str):
                raise ValueError("invalid resource")
            if urlsplit(resource["url"]).scheme != "https" or not urlsplit(resource["url"]).hostname:
                raise ValueError("resource is not HTTPS")
        amount_key = "amount" if version == 2 else "maxAmountRequired"
        options = []
        for a in accepts:
            if not isinstance(a,dict) or any(not isinstance(a.get(k),str) or not a[k] or len(a[k]) > 256 for k in ("scheme","network","asset","payTo",amount_key)):
                raise ValueError("invalid option")
            if not re.fullmatch(r"[0-9]{1,80}",a[amount_key]):
                raise ValueError("invalid amount")
            if type(a.get("maxTimeoutSeconds")) is not int or a["maxTimeoutSeconds"] <= 0:
                raise ValueError("invalid timeout")
            options.append({"scheme":a["scheme"],"network":a["network"],"asset":a["asset"],"amount_atomic_units":a[amount_key],"timeout_seconds":a["maxTimeoutSeconds"]})
        result.update(state="challenge_candidate", version=version, options=options)
    except (ValueError, TypeError, RecursionError, UnicodeError, binascii.Error):
        result["state"] = "malformed_or_unrecognized_402"
    return result
