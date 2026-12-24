import copy
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("assess_recovery", ROOT / "automation/assess_recovery.py")
MOD = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MOD)


class RecoveryTests(unittest.TestCase):
    def sample(self, name="recovery-met"):
        return json.loads((ROOT / "sample-data" / (name + ".json")).read_text())

    def test_met(self):
        result = MOD.assess(self.sample())
        self.assertEqual(result["decision"], "REVIEW_READY")
        self.assertEqual([x["observed_minutes"] for x in result["objectives"]], [5, 35])

    def test_breach(self):
        result = MOD.assess(self.sample("recovery-breach"))
        self.assertEqual(result["decision"], "HOLD")
        self.assertEqual([x["status"] for x in result["objectives"]], ["BREACHED", "BREACHED"])

    def test_unknown(self):
        result = MOD.assess(self.sample("recovery-incomplete"))
        self.assertEqual(result["decision"], "HOLD")
        self.assertEqual([x["status"] for x in result["objectives"]], ["UNKNOWN", "UNKNOWN"])

    def test_exact_thresholds(self):
        data = self.sample()
        data.update(rpo_target_minutes=5, rto_target_minutes=35)
        self.assertEqual(MOD.assess(data)["decision"], "REVIEW_READY")

    def test_subminute_breach(self):
        data = self.sample()
        data.update(rpo_target_minutes=5, recovery_point_at="2026-01-15T09:54:59Z")
        self.assertEqual(MOD.assess(data)["objectives"][0]["status"], "BREACHED")

    def test_elapsed_rto_breach_without_restore(self):
        data = self.sample("recovery-incomplete")
        data["assessed_at"] = "2026-01-15T11:01:00Z"
        result = MOD.assess(data)
        self.assertEqual(result["objectives"][1]["status"], "BREACHED")
        self.assertIsNone(result["objectives"][1]["observed_minutes"])

    def test_unattested_recovery_point(self):
        data = self.sample()
        data["checks"][2]["status"] = "FAIL"
        self.assertEqual(MOD.assess(data)["objectives"][0]["status"], "UNKNOWN")

    def test_claimed_restore_without_acceptance(self):
        data = self.sample()
        data["checks"][9]["status"] = "PENDING"
        self.assertEqual(MOD.assess(data)["objectives"][1]["status"], "UNKNOWN")

    def test_primary_writer_isolation_blocks(self):
        data = self.sample()
        data["checks"][1]["status"] = "FAIL"
        self.assertEqual(MOD.assess(data)["decision"], "HOLD")

    def test_missing_gate(self):
        data = self.sample()
        data["checks"].pop()
        with self.assertRaises(ValueError): MOD.assess(data)

    def test_duplicate_gate(self):
        data = self.sample()
        data["checks"][1] = copy.deepcopy(data["checks"][0])
        with self.assertRaises(ValueError): MOD.assess(data)

    def test_pass_without_evidence(self):
        data = self.sample()
        data["checks"][0]["evidence_id"] = ""
        with self.assertRaises(ValueError): MOD.assess(data)

    def test_invalid_status(self):
        data = self.sample()
        data["checks"][0]["status"] = "OK"
        with self.assertRaises(ValueError): MOD.assess(data)

    def test_invalid_chronology(self):
        data = self.sample()
        data["recovery_point_at"] = "2026-01-15T10:01:00Z"
        with self.assertRaises(ValueError): MOD.assess(data)

    def test_invalid_target(self):
        data = self.sample()
        data["rto_target_minutes"] = True
        with self.assertRaises(ValueError): MOD.assess(data)

    def test_nonfictional_evidence(self):
        data = self.sample()
        data["checks"][0]["evidence_id"] = "INC123"
        with self.assertRaises(ValueError): MOD.assess(data)

    def test_duplicate_json_key(self):
        with self.assertRaises(ValueError):
            json.loads('{"x":1,"x":2}', object_pairs_hook=MOD.strict_object)

    def test_cli_exit_codes(self):
        for name, expected in [("recovery-met", 0), ("recovery-breach", 2), ("recovery-incomplete", 2)]:
            with self.subTest(name=name):
                proc = subprocess.run([sys.executable, str(ROOT / "automation/assess_recovery.py"),
                    str(ROOT / "sample-data" / (name + ".json"))], capture_output=True, text=True)
                self.assertEqual(proc.returncode, expected)
                self.assertIn("decision", json.loads(proc.stdout))
        bad = subprocess.run([sys.executable, str(ROOT / "automation/assess_recovery.py"),
                              str(ROOT / "sample-data/missing.json")], capture_output=True, text=True)
        self.assertEqual(bad.returncode, 3)

if __name__ == "__main__":
    unittest.main()
