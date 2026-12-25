#!/usr/bin/env python3
import contextlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from capture_check import main

class Tests(unittest.TestCase):
    def test_success_failure_and_preserve(self):
        with tempfile.TemporaryDirectory() as d:
            log = Path(d) / "test.log"
            args = ["--label", "test", "--cwd", d, "--log", str(log),
                    "--", sys.executable, "-c", "print('actual evidence')"]
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main(args), 0)
            self.assertIn("actual evidence", log.read_text())
            self.assertEqual(json.loads(Path(str(log)+".json").read_text())["status"], "EXITED_OK")
            with contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(main(args), 2)
            self.assertIn("actual evidence", log.read_text())
            fail = ["--label", "failed", "--cwd", d, "--log", str(Path(d)/"fail.log"),
                    "--", sys.executable, "-c", "raise SystemExit(4)"]
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main(fail), 1)

    def test_timeout(self):
        with tempfile.TemporaryDirectory() as d:
            log = Path(d)/"timeout.log"
            args = ["--label", "timeout", "--cwd", d, "--log", str(log), "--timeout", "0.1",
                    "--", sys.executable, "-c", "import time; time.sleep(5)"]
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main(args), 2)
            self.assertEqual(json.loads(Path(str(log)+".json").read_text())["status"], "TIMEOUT")

if __name__ == "__main__":
    unittest.main()
