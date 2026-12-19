from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import build_rulesets  # noqa: E402


class RulesetTests(unittest.TestCase):
    def test_build_and_validate(self):
        self.assertEqual(build_rulesets.build_all(), 0)
        surge_files = list((ROOT / "rules" / "surge").glob("*.list"))
        clash_files = list((ROOT / "rules" / "clash").glob("*.yaml"))
        self.assertEqual(len(surge_files), len(clash_files))
        self.assertGreaterEqual(len(surge_files), 7)


if __name__ == "__main__":
    unittest.main()
