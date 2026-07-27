import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "software-architecture-maestro"
SCRIPTS = SKILL / "scripts"
sys.path.insert(0, str(SCRIPTS))
from validate_artifact import validate  # noqa: E402

PACKAGE_VALIDATOR = SCRIPTS / "validate_architecture_package.py"
EXAMPLE = ROOT / "examples" / "hybrid-vendor-operations"
FIXTURES = ROOT / "tests" / "fixtures"

class ArtifactTests(unittest.TestCase):
    def test_all_full_example_artifacts_validate(self):
        for path in sorted(EXAMPLE.glob("*.json")):
            with self.subTest(path=path.name):
                self.assertEqual(validate(path), [])

    def test_full_package_validates(self):
        result = subprocess.run(
            [sys.executable, str(PACKAGE_VALIDATOR), str(EXAMPLE)],
            cwd=ROOT, text=True, capture_output=True
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_critical_gap_blocks_high_readiness(self):
        errors = validate(FIXTURES / "invalid-quality-readiness.json")
        self.assertTrue(errors)
        self.assertIn("critical", " ".join(errors).lower())

    def test_unverified_companion_repository_fails(self):
        errors = validate(FIXTURES / "invalid-companion-repository.json")
        self.assertTrue(errors)
        self.assertIn("verified companion repository", " ".join(errors).lower())

    def test_manifest_lists_one_of_each_artifact(self):
        manifest = json.loads((EXAMPLE / "architecture-package-manifest.json").read_text())
        types = [a["artifact_type"] for a in manifest["artifacts"]]
        self.assertEqual(len(types), len(set(types)))
        self.assertEqual(len(types), 12)

if __name__ == "__main__":
    unittest.main()
