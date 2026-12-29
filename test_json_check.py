import io
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from json_check import main


class ValidatorTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def invoke(self, *paths):
        with redirect_stdout(io.StringIO()) as out, redirect_stderr(io.StringIO()) as err:
            code = main(list(map(str, paths)))
        return code, out.getvalue(), err.getvalue()

    def test_nested_and_deduplicated(self):
        folder = self.root / "data"
        folder.mkdir()
        file = folder / "ok.json"
        file.write_text('{"city":"İzmir"}', encoding="utf-8")
        code, out, _ = self.invoke(self.root, file)
        self.assertEqual(code, 0)
        self.assertIn("1 checked", out)

    def test_invalid_reports_location_without_editing(self):
        file = self.root / "bad.json"
        file.write_bytes(b"[\n]")
        self.assertEqual(self.invoke(file)[0], 0)
        file.write_bytes(b"[\n,]")
        code, _, err = self.invoke(file)
        self.assertEqual(code, 1)
        self.assertIn("line 2, column 1", err)
        self.assertEqual(file.read_bytes(), b"[\n,]")

    def test_invalid_constants_encoding_and_missing_file(self):
        file = self.root / "bad.json"
        self.assertEqual(self.invoke(file)[0], 1)
        for data in (b"NaN", b"Infinity", b"\xff"):
            file.write_bytes(data)
            self.assertEqual(self.invoke(file)[0], 1)

    def test_empty_directory(self):
        self.assertEqual(self.invoke(self.root)[0], 2)
