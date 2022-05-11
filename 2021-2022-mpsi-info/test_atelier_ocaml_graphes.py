from pathlib import Path
import os
import shutil
import subprocess
import sys
import tempfile
import unittest


class AtelierTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temp.cleanup)
        directory = Path(cls.temp.name)
        filename = 'atelier_ocaml_graphes.ml'
        shutil.copy2(Path(__file__).with_name(filename), directory / filename)
        compiler = os.environ.get("OCAMLC") or shutil.which("ocamlc")
        if not compiler:
            candidate = Path.home() / ".opam" / "default" / "bin" / "ocamlc"
            if candidate.is_file(): compiler = str(candidate)
        if not compiler: raise RuntimeError("Compilateur OCaml absent : installer ocamlc ou définir OCAMLC.")
        cls.executable = directory / "exercise"
        build = subprocess.run([compiler, "-o", str(cls.executable), filename],
                               cwd=directory, text=True, capture_output=True)
        if build.returncode: raise RuntimeError(build.stderr)

    def lancer(self, arguments):
        return subprocess.run([str(self.executable)] + arguments, cwd=self.temp.name,
                              text=True, capture_output=True)

    def test_01_base(self):
        for arguments, code, output in [(['base', '1', '1:2', '1:3', '2:4', '4:1'], 0, '1 2 4 3\n')]:
            with self.subTest(arguments=arguments):
                result = self.lancer(arguments)
                self.assertEqual(result.returncode, code, result.stderr)
                if output is not None: self.assertEqual(result.stdout, output)
                if code: self.assertIn("Erreur", result.stderr)

    def test_02_base(self):
        for arguments, code, output in [(['base', '2'], 0, '2\n'), (['base', '1', '1-2'], 2, None)]:
            with self.subTest(arguments=arguments):
                result = self.lancer(arguments)
                self.assertEqual(result.returncode, code, result.stderr)
                if output is not None: self.assertEqual(result.stdout, output)
                if code: self.assertIn("Erreur", result.stderr)

    def test_03_extension(self):
        for arguments, code, output in [(['extension', '1', '4', '1:2', '1:3', '2:4'], 0, '2\n')]:
            with self.subTest(arguments=arguments):
                result = self.lancer(arguments)
                self.assertEqual(result.returncode, code, result.stderr)
                if output is not None: self.assertEqual(result.stdout, output)
                if code: self.assertIn("Erreur", result.stderr)

    def test_04_extension(self):
        for arguments, code, output in [(['extension', '1', '9'], 0, 'impossible\n'), (['extension', '1', '1'], 0, '0\n'), (['extension', '1'], 2, None)]:
            with self.subTest(arguments=arguments):
                result = self.lancer(arguments)
                self.assertEqual(result.returncode, code, result.stderr)
                if output is not None: self.assertEqual(result.stdout, output)
                if code: self.assertIn("Erreur", result.stderr)

if __name__ == "__main__":
    unittest.main()
