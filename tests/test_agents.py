import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

skill = Path(__file__).resolve().parents[1] / "skills/whythen-agent-ready"
sys.path.insert(0, str(skill / "scripts"))
from build_agents import build


class Agents(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.dest = Path(temp.name) / "output"
        self.config = skill / "assets/example.json"

    def test_minimal(self):
        build(self.config, self.dest, {"skill"})
        root = self.dest / "public/.well-known/agent-skills"
        entry = json.loads((root/"index.json").read_text())["skills"][0]
        body = (self.dest/"public"/entry["url"].lstrip("/")).read_bytes()
        self.assertEqual(entry["digest"], "sha256:" + hashlib.sha256(body).hexdigest())
        self.assertFalse((self.dest/"server").exists())
        with self.assertRaises(FileExistsError):
            build(self.config, self.dest, {"skill"})

    def test_foreign_url(self):
        bad = self.dest.parent / "bad.json"
        config = json.loads(self.config.read_text())
        config["assessment"] = "//elsewhere.example/#form"
        bad.write_text(json.dumps(config))
        with self.assertRaises(ValueError):
            build(bad, self.dest, {"webmcp"})

    @unittest.skipUnless(__import__("shutil").which("node"), "Requires node")
    def test_navigation(self):
        build(self.config, self.dest, {"webmcp"})
        subprocess.run(["node", "-e", """
const vm = require('node:vm'), assert = require('node:assert/strict');
const source = require('node:fs').readFileSync(process.argv[1], 'utf8');
(async () => {
  for (const mode of ['window','document','navigator','none']) {
    let called = 0, registered;
    const env = {window:{}, navigator:{}, document:{getElementById(id) {
      assert.equal(id,'assessment');
      return {scrollIntoView(){called++},get value(){throw Error('private')}};
    }}};
    if(mode !== 'none') env[mode][mode === 'window'?'toolManager':'modelContext'] =
       {registerTool(tool){registered=tool}};
    vm.runInNewContext(source, env);
    assert.equal(called,0);
    if(mode === 'none'){assert.equal(registered,undefined);continue;}
    const result = await registered.execute({});
    assert.equal(called,1);
    assert.equal(result.content[0].text,'Assessment opened.');
  }
})().catch(e=>{console.error(e);process.exitCode=1});
""", self.dest/"public/open-assessment.js"], check=True)
