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
        filename = "ocaml_variantes.ml"
        shutil.copy2(Path(__file__).with_name(filename), directory / filename)
        cls.executable = directory / "exercise"
        built = subprocess.run([compiler, "-w", "+a", "-o", str(cls.executable), filename],
                               cwd=directory, text=True, capture_output=True)
        if built.returncode:
            raise RuntimeError("Compilation OCaml échouée : " + built.stderr)

    def lancer(self, *arguments):
        return subprocess.run([str(self.executable), *map(str, arguments)],
                              cwd=self.temp.name, text=True, capture_output=True)

    def test_rectangle(self):
        result = self.lancer("rectangle", 3, 4)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.strip(), "aire=12.000000 perimetre=14.000000")

    def test_disque(self):
        import math
        result = self.lancer("disque", 2)
        self.assertEqual(result.returncode, 0)
        fields = dict(field.split("=") for field in result.stdout.split())
        self.assertAlmostEqual(float(fields["aire"]), 4 * math.pi, places=5)
        self.assertAlmostEqual(float(fields["perimetre"]), 4 * math.pi, places=5)

    def test_arguments_invalides(self):
        for args in [("disque", -1), ("disque", "nan"), ("rectangle", 1), ("triangle", 2)]:
            result = self.lancer(*args)
            self.assertEqual(result.returncode, 2)
            self.assertIn("Erreur", result.stderr)

if __name__ == "__main__":
    unittest.main()
