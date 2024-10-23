"""Compile et vérifie le programme C11 autonome en dossier temporaire."""
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


class ProgrammeCTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temporaire = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temporaire.cleanup)
        cls.dossier = Path(cls.temporaire.name)
        source = Path(__file__).with_name("c_tableaux.c")
        shutil.copy2(source, cls.dossier / source.name)
        cls.executable = cls.dossier / "c_tableaux"
        compilation = subprocess.run(
            ["cc", "-std=c11", "-Wall", "-Wextra", "-Werror", "-pedantic",
             source.name, "-o", str(cls.executable)],
            cwd=cls.dossier, text=True, capture_output=True, check=False)
        if compilation.returncode:
            raise AssertionError(compilation.stdout + compilation.stderr)

    def executer(self, *arguments):
        return subprocess.run(
            [str(self.executable), *(str(a) for a in arguments)],
            cwd=self.dossier, text=True, capture_output=True, check=False)

    def test_reference(self):
        resultat = self.executer(2, -5, 9)
        self.assertEqual(resultat.returncode, 0)
        self.assertEqual(resultat.stdout, "somme=6 min=-5 max=9\n")

    def test_singleton_et_grande_somme(self):
        self.assertEqual(self.executer(0).stdout, "somme=0 min=0 max=0\n")
        self.assertEqual(self.executer(*([1000000] * 1000)).stdout,
                         "somme=1000000000 min=1000000 max=1000000\n")

    def test_erreurs(self):
        for arguments in [(), ("abc",), ("1x",), ("999999999999999999999",), ("1000001",)]:
            with self.subTest(arguments=arguments):
                self.assertEqual(self.executer(*arguments).returncode, 2)

if __name__ == "__main__":
    unittest.main()
