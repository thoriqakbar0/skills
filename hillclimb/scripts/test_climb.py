"""Exercise the installed CLI against disposable runs."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


class Ledger(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "history.jsonl"

    def cli(self, *args, fail=False):
        result = subprocess.run([sys.executable, str(Path(__file__).with_name("climb.py")),
                                 str(self.path), *map(str, args), "--note", "fixture"],
                                text=True, capture_output=True)
        if fail:
            self.assertNotEqual(result.returncode, 0)
            return
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def test_latency(self):
        self.cli("init", "min", "--limit", 3, "--noise", 2, "--score", 100, "--passed")
        self.assertEqual(self.cli("add", "a", "--parent", "base", "--score", 98, "--passed")["best"], "base")
        self.assertEqual(self.cli("add", "b", "--parent", "base", "--score", 40)["best"], "base")
        self.assertEqual(self.cli("add", "c", "--parent", "base", "--score", 90, "--passed")["best"], "c")
        self.cli("add", "d", "--parent", "c", "--score", 80, "--passed", fail=True)

    def test_rubric_and_drift(self):
        self.cli("init", "max", "--limit", 12, "--noise", 0, "--score", 0, "--passed")
        parent = "base"
        for i in range(1, 9):
            result = self.cli("add", i, "--parent", parent, "--score", i, "--passed",
                              "--proxy", i if i <= 6 else -i, "--version", "sample")
            parent = result["best"]
            self.assertEqual(parent, str(i))
            expected = "provisional" if i < 6 else "validated" if i == 6 else "invalid"
            self.assertEqual(result["proxies"]["sample"]["state"], expected)
        result = self.cli("add", "screen", "--parent", parent, "--proxy", 100, "--version", "v2", "--passed")
        self.assertEqual((result["best"], result["verdict"]), ("8", "provisional"))

    def test_preferences(self):
        self.cli("init", "pair", "--limit", 4, "--noise", .1, "--score", 0, "--passed")
        for name, parent, margin in [("a", "base", .6), ("b", "a", .2)]:
            self.assertEqual(self.cli("add", name, "--parent", parent, "--score", margin, "--passed")["best"], name)
        self.cli("add", "stale", "--parent", "a", "--score", .9, "--passed", fail=True)
        self.assertEqual(self.cli("add", "tie", "--parent", "b", "--score", 0, "--passed")["best"], "b")


if __name__ == "__main__":
    unittest.main()
