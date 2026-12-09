import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from edge_inference_lab.policies import study_policies


class ListPoliciesTests(unittest.TestCase):
    def test_list_matches_runnable_policies_without_writing_outputs(self):
        script = Path(__file__).resolve().parents[1] / "run_lab.py"
        with tempfile.TemporaryDirectory() as tmp:
            cmd = [sys.executable, str(script), "--list-policies"]
            entries = json.loads(subprocess.check_output(cmd, cwd=tmp))
            self.assertEqual([p.name for p in study_policies()], [row["name"] for row in entries])
            history = next(row for row in entries if row["name"] == "pd_history")
            self.assertEqual(history["retention"], "history")
            self.assertTrue(history["preload"])
            self.assertNotEqual(subprocess.run([*cmd, "--output", "out"], cwd=tmp, capture_output=True).returncode, 0)
            self.assertEqual(list(Path(tmp).iterdir()), [])
