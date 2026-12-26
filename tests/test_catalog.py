from pathlib import Path
import json
import unittest
ROOT = Path(__file__).resolve().parents[1]
class CatalogTests(unittest.TestCase):
    def test_three_roles_exist_and_are_nonempty(self):
        for role in ("planner", "coder", "reviewer"):
            path = ROOT / "upstream/AG-UI/agents" / role / "skill.md"
            self.assertTrue(path.is_file(), role)
            self.assertGreater(len(path.read_text(encoding="utf-8").strip()), 40, role)
    def test_catalog_describes_text_not_runtime(self):
        catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
        self.assertIn("planner", [role["id"] for role in catalog["roles"]])
        self.assertIn("reviewer", [role["id"] for role in catalog["roles"]])
        self.assertFalse(catalog["runtime_included"])
if __name__ == "__main__": unittest.main()
