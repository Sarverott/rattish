"""Smoke tests: the interpreter starts and its implemented commands run."""

import contextlib
import io
import unittest

from rattish import RattishProcessor


class InterpreterTest(unittest.TestCase):
    def run_script(self, script):
        rat = RattishProcessor()
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            rat + script
        return rat, out.getvalue()

    def test_starts_with_default_meaningspace(self):
        self.assertEqual(RattishProcessor().mode, "default")

    def test_set_and_append_variable(self):
        rat, _ = self.run_script("$name\n=rat\n+tish")
        self.assertEqual(rat.memory["name"], "rattish")

    def test_lines_without_command_char_are_comments(self):
        rat, out = self.run_script("$x\n=1\nthis is a comment\n 2 so is this")
        self.assertEqual(rat.memory["x"], "1")
        self.assertEqual(out, "")


if __name__ == "__main__":
    unittest.main()
