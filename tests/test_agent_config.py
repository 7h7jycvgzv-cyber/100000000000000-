import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class AgentConfigTest(unittest.TestCase):
    """Every AI reads the same rules in AGENTS.md."""

    def test_claude_code_imports_agents_md(self):
        self.assertIn("@AGENTS.md", (ROOT / "CLAUDE.md").read_text(encoding="utf-8"))

    def test_gemini_cli_reads_agents_md(self):
        settings = json.loads((ROOT / ".gemini" / "settings.json").read_text(encoding="utf-8"))
        self.assertIn("AGENTS.md", settings["context"]["fileName"])
