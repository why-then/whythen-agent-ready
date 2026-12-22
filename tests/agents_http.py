"""With the optional SDK installed, exercise a fresh local server over HTTP."""
import json
import os
from pathlib import Path
import socket
import subprocess
import sys
import tempfile
import time
from urllib.request import Request, urlopen

skill = Path(__file__).resolve().parents[1] / "skills/whythen-agent-ready"
with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp) / "stage"
    subprocess.run([sys.executable, skill / "scripts/build_agents.py", skill / "assets/example.json",
                    root, "--include", "mcp"], check=True)
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    proc = subprocess.Popen([sys.executable, root / "server/server.py"], env=dict(os.environ, PORT=str(port)))
    try:
        for _ in range(100):
            if proc.poll() is not None:
                raise RuntimeError("Server exited")
            try:
                socket.create_connection(("127.0.0.1", port), timeout=.2).close()
                break
            except OSError:
                time.sleep(.1)

        def rpc(method, params):
            data = dict(jsonrpc="2.0", method=method, params=params)
            if not method.startswith("notifications/"):
                data["id"] = 1
            request = Request(f"http://127.0.0.1:{port}/mcp", data=json.dumps(data).encode(),
                              headers={"Content-Type":"application/json","Accept":"application/json, text/event-stream"})
            with urlopen(request, timeout=5) as r:
                if "id" not in data:
                    assert r.status == 202
                    return
                return json.load(r)

        init = rpc("initialize", dict(protocolVersion="2025-11-25", capabilities={},
                                      clientInfo=dict(name="test", version="1")))
        assert "tools" in init["result"]["capabilities"]
        rpc("notifications/initialized", {})
        tools = rpc("tools/list", {})["result"]["tools"]
        expected = {"get_pricing":"USD 500", "get_case_studies":"/work", "start_assessment":"/#assessment"}
        assert {t["name"] for t in tools} == set(expected)
        for name, text in expected.items():
            result = rpc("tools/call", dict(name=name, arguments={}))["result"]
            assert text in result["content"][0]["text"]
        bad = rpc("tools/call", dict(name="get_pricing", arguments={"extra":"synthetic"}))
        assert "error" in bad or bad["result"]["isError"], bad
        print("MCP passed")
    finally:
        proc.terminate()
        proc.wait(timeout=10)
