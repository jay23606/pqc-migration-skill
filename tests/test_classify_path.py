import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "pqc-migration", "scripts"))

import scan_repo  # noqa: E402


class TestClassifyPath(unittest.TestCase):
    def test_common_test_suffixes_classified_as_tests(self):
        for rel in (
            "src/auth_test.py",
            "src/app.test.tsx",
            "src/app.spec.tsx",
            "src/AuthTest.java",
            "src/AuthTests.java",
            "src/AuthTests.cs",
        ):
            with self.subTest(path=rel):
                self.assertEqual(scan_repo.classify_path(rel), "tests", rel)

    def test_source_names_containing_test_are_not_tests(self):
        for rel in (
            "src/Latest.java",
            "src/Contest.java",
            "src/Protest.java",
            "src/Contests.cs",
        ):
            with self.subTest(path=rel):
                self.assertEqual(scan_repo.classify_path(rel), "src", rel)


if __name__ == "__main__":
    unittest.main()
