"""Compile réellement le module OCaml dans un dossier temporaire puis teste son CLI."""
from pathlib import Path
import os
import shutil
import subprocess
import tempfile
import unittest


class OcamlTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        compiler = os.environ.get("OCAMLC") or shutil.which("ocamlc")
        if not compiler:
            candidate = Path.home() / ".opam" / "default" / "bin" / "ocamlc"
            if candidate.is_file():
                compiler = str(candidate)
        if not compiler:
            raise RuntimeError("Compilateur OCaml absent : installer ocamlc ou définir OCAMLC.")
        cls.temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temp.cleanup)
        directory = Path(cls.temp.name)
        filename = "ocaml_filtrage.ml"
        shutil.copy2(Path(__file__).with_name(filename), directory / filename)
        cls.executable = directory / "exercise"
        built = subprocess.run([compiler, "-w", "+a", "-o", str(cls.executable), filename],
                               cwd=directory, text=True, capture_output=True)
        if built.returncode:
            raise RuntimeError("Compilation OCaml échouée : " + built.stderr)

    def lancer(self, *arguments):
        return subprocess.run([str(self.executable), *map(str, arguments)],
                              cwd=self.temp.name, text=True, capture_output=True)

    def test_reference_et_ordre(self):
        result = self.lancer(3, 2, -4, 7, 0, 2)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.strip(), "2 -4 0 2")

    def test_vide_et_aucun_pair(self):
        for args in [(), (1, 3, -5)]:
            result = self.lancer(*args)
            self.assertEqual(result.returncode, 0)
            self.assertEqual(result.stdout.strip(), "")

    def test_argument_invalide(self):
        result = self.lancer("2.5")
        self.assertEqual(result.returncode, 2)
        self.assertIn("entier", result.stderr)

if __name__ == "__main__":
    unittest.main()
