#!/usr/bin/env python3
import contextlib
import io
from pathlib import Path
import tempfile
import unittest
from cpp_quality import count_lines, main, collect

class Tests(unittest.TestCase):
    def test_mix_and_decorations(self):
        s = '// useful\nint a; // mixed\n/**\n * documents value\n */\n\n// -----\n'
        self.assertEqual(count_lines(s), {"code": 1, "comment": 2, "ignored": 4})

    def test_raw_and_quoted(self):
        s = 'auto s = R"x(visible\n// not comment\n)x";\nconst char* p = "/* no */";\n// yes\n'
        self.assertEqual(count_lines(s), {"code": 4, "comment": 1, "ignored": 0})

    def test_qt_generated_vs_handwritten(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "ui_custom.cpp").write_text("int custom;\n")
            (root / "ui_generated.h").write_text("// Form generated from reading UI file\n")
            self.assertEqual([p.name for p in collect(root, ["."], [])], ["ui_custom.cpp"])

    def test_scope_and_threshold(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            for d in ("src", "tests", "src/generated"):
                (root / d).mkdir(parents=True, exist_ok=True)
            (root / "src/a.cpp").write_text("// docs\nint a;\n", encoding="utf-8")
            (root / "src/generated/no.cpp").write_text("int b;\n", encoding="utf-8")
            (root / "tests/t.cpp").write_text("int c;\n", encoding="utf-8")
            base = ["comments", "--root", folder, "--production", "src", "--extra", "tests"]
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main(base), 0)
                self.assertEqual(main(base + ["--threshold", "40"]), 1)
            with contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(main(["comments", "--root", folder, "--production", "missing"]), 2)

if __name__ == "__main__":
    unittest.main()
