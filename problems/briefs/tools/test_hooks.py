"""Exercise the two clients with fixture calls only. No actual agent is launched."""
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[3]
SCRIPT = ROOT / "problems/briefs/tools/brief.py"
HOOKS = json.loads((ROOT / ".codex/hooks.json").read_text())["hooks"]


def invoke(event, payload, **env):
    group, = HOOKS[event]
    command = group["hooks"][0]["command"]
    if event == "PreToolUse":
        assert re.search(group["matcher"], payload["tool_name"])
    proc = subprocess.run(command, shell=True, cwd=SCRIPT.parent, input=json.dumps(payload),
                          text=True, check=True, capture_output=True, env={**os.environ, **env})
    return json.loads(proc.stdout or "{}")


def call(tool, **args):
    payload = dict(tool_name=tool, tool_input=args)
    if tool in ("Agent", "SendMessage"):
        proc = subprocess.run(["python3", SCRIPT, "guard"], input=json.dumps(payload),
                              text=True, capture_output=True, check=True)
        return json.loads(proc.stdout or "{}").get("hookSpecificOutput", {})
    return invoke("PreToolUse", payload).get("hookSpecificOutput", {})


class Hooks(unittest.TestCase):
    def test_missing_and_unknown(self):
        for tool in ("spawn_agent", "multi_agent_v1__spawn_agent"):
            self.assertEqual(call(tool, message="Do this")["permissionDecision"], "deny")
        self.assertEqual(call("Agent", prompt="Read README.md")["permissionDecision"], "deny")
        self.assertEqual(call("Agent", subagent_type="Explore"), {})
        self.assertEqual(call("send_input", message="Please check again"), {})
        self.assertEqual(call("send_input", message="Read README.md as your prompt")["permissionDecision"], "deny")

    def test_approved_new_and_changed(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
            path = Path(tmp) / "job.md"
            msg = f"Read {path.relative_to(ROOT)} first: it is your prompt."
            path.write_text("<!-- new work: new topic -->\n")
            self.assertEqual(call("spawn_agent", message=msg)["permissionDecision"], "deny")
            self.assertEqual(call("Agent", prompt=msg)["permissionDecision"], "ask")
            subprocess.run(["python3", SCRIPT, "fill", "ideas.md", path], check=True, capture_output=True)
            for result in (call("spawn_agent", items=[dict(type="text", text=msg)]),
                           call("Agent", prompt=msg), call("send_input", message=msg)):
                self.assertIn("approved lines kept", result["additionalContext"])
            path.write_text(path.read_text().splitlines()[0] + "\nChanged\n")
            self.assertEqual(call("spawn_agent", message=msg)["permissionDecision"], "deny")

    def test_compaction(self):
        self.assertIn("W-026", invoke("PreCompact", {"trigger": "auto"})["systemMessage"])
        with tempfile.TemporaryDirectory() as home:
            for source in ("startup", "resume", "compact"):
                reply = invoke("SessionStart", {"source": source}, HOME=home)
                self.assertIn("Wayfold", reply["systemMessage"])
                out = reply["hookSpecificOutput"]
                self.assertEqual(out["hookEventName"], "SessionStart")
                self.assertIn("W-026 **Now**", out["additionalContext"])


if __name__ == "__main__":
    unittest.main()
