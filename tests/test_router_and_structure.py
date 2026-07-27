import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "software-architecture-maestro"
SCRIPTS = SKILL / "scripts"
sys.path.insert(0, str(SCRIPTS))
from route_architecture_request import route  # noqa: E402

AUDIT = SCRIPTS / "audit_architecture_repository.py"
LINKS = SCRIPTS / "check_internal_links.py"

class RouterAndStructureTests(unittest.TestCase):
    def test_router_detects_hybrid_companion_context(self):
        data = route("Design an Airtable and ClickUp system synchronized by n8n")
        self.assertIn("workflow_centric", data["workload_archetypes"])
        self.assertIn("companion-skill-plan.json", data["required_artifacts"])
        self.assertIn("references/companion-skills.md", data["required_references"])

    def test_router_detects_ai_native(self):
        data = route("Design an AI agent with RAG and tool calling")
        self.assertIn("ai_native", data["workload_archetypes"])

    def test_skill_audit_passes(self):
        result = subprocess.run([sys.executable, str(AUDIT), str(SKILL)], cwd=ROOT, text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("ERRORS: 0", result.stdout)

    def test_internal_links_pass(self):
        result = subprocess.run([sys.executable, str(LINKS)], cwd=ROOT, text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_single_skill_entrypoint(self):
        self.assertEqual(len(list(SKILL.rglob("SKILL.md"))), 1)

    def test_skill_control_plane_under_500_lines(self):
        lines = (SKILL / "SKILL.md").read_text().splitlines()
        self.assertLessEqual(len(lines), 500)

    def test_all_references_are_directly_linked(self):
        text = (SKILL / "SKILL.md").read_text()
        for ref in (SKILL / "references").glob("*.md"):
            self.assertIn(f"references/{ref.name}", text)

if __name__ == "__main__":
    unittest.main()
