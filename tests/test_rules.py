import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS_DIR = os.path.join(ROOT, "pqc-migration", "scripts")
FIXTURES_DIR = os.path.join(ROOT, "tests", "fixtures", "rules")

if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

import scan_repo  # noqa: E402


class TestRules(unittest.TestCase):
    def test_every_rule_has_pos_and_neg_fixtures(self):
        for rid, _, _, _, _, _ in scan_repo.RULES:
            pos_dir = os.path.join(FIXTURES_DIR, rid, "pos")
            neg_dir = os.path.join(FIXTURES_DIR, rid, "neg")
            self.assertTrue(os.path.isdir(pos_dir), f"Missing pos/ fixtures for rule {rid}")
            self.assertTrue(os.path.isdir(neg_dir), f"Missing neg/ fixtures for rule {rid}")
            pos_files = [f for f in os.listdir(pos_dir) if os.path.isfile(os.path.join(pos_dir, f))]
            neg_files = [f for f in os.listdir(neg_dir) if os.path.isfile(os.path.join(neg_dir, f))]
            self.assertTrue(pos_files, f"Empty pos/ fixtures for rule {rid}")
            self.assertTrue(neg_files, f"Empty neg/ fixtures for rule {rid}")

            findings_pos, _ = scan_repo.scan(pos_dir, [])
            got_pos = {f["rule"] for f in findings_pos}
            self.assertIn(rid, got_pos, f"pos/ fixture for {rid} did not trigger {rid}; got {got_pos}")

            findings_neg, _ = scan_repo.scan(neg_dir, [])
            got_neg = {f["rule"] for f in findings_neg}
            self.assertNotIn(rid, got_neg, f"neg/ fixture for {rid} unexpectedly triggered {rid}")

    def test_old_runtime_matches_from_with_platform_flag(self):
        import tempfile
        cases = (
            ("FROM --platform=linux/amd64 python:3.11-slim\n", True),
            ("FROM --platform=linux/amd64 python:3.13-slim\n", False),
        )
        for content, expect in cases:
            with tempfile.TemporaryDirectory() as tmp:
                with open(os.path.join(tmp, "Dockerfile"), "w", encoding="utf-8") as fh:
                    fh.write(content)
                findings, _ = scan_repo.scan(tmp, [])
                got = {f["rule"] for f in findings}
                if expect:
                    self.assertIn("old-runtime", got, f"--platform FROM not flagged; got {got}")
                else:
                    self.assertNotIn("old-runtime", got, f"--platform FROM wrongly flagged; got {got}")

    def test_cryptography_padding_oaep_and_pss_flagged_for_any_variable(self):
        import tempfile
        content = (
            "from cryptography.hazmat.primitives.asymmetric import padding\n"
            'ct = pub_key.encrypt(b"hi", padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None))\n'
            'sig = priv_key.sign(b"hi", padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH), hashes.SHA256())\n'
        )
        with tempfile.TemporaryDirectory() as tmp:
            with open(os.path.join(tmp, "pycrypto.py"), "w", encoding="utf-8") as fh:
                fh.write(content)
            findings, _ = scan_repo.scan(tmp, [])
            got = {f["rule"] for f in findings}
            self.assertIn("rsa-encrypt", got, f"padding.OAEP not flagged as rsa-encrypt; got {got}")
            self.assertIn("rsa-sign", got, f"padding.PSS not flagged as rsa-sign; got {got}")

    def test_commented_padding_oaep_is_downgraded_to_info(self):
        import tempfile
        content = (
            "# ct = pub_key.encrypt(b'hi', padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None))\n"
        )
        with tempfile.TemporaryDirectory() as tmp:
            with open(os.path.join(tmp, "pycrypto.py"), "w", encoding="utf-8") as fh:
                fh.write(content)
            findings, _ = scan_repo.scan(tmp, [])
            hits = [f for f in findings if f["rule"] == "rsa-encrypt"]
            self.assertTrue(hits, "commented padding.OAEP produced no rsa-encrypt finding")
            self.assertEqual(hits[0]["severity"], "INFO",
                             f"commented padding.OAEP should be INFO, got {hits[0]['severity']}")
            self.assertEqual(hits[0]["confidence"], "low",
                             f"commented padding.OAEP should be low confidence, got {hits[0]['confidence']}")


if __name__ == "__main__":
    unittest.main()
