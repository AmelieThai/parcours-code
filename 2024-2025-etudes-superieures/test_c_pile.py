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
        source = Path(__file__).with_name("c_pile.c")
        shutil.copy2(source, cls.dossier / source.name)
        cls.executable = cls.dossier / "c_pile"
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

    def test_ordre_lifo(self):
        resultat = self.executer(1, 2, "pop", "pop")
        self.assertEqual(resultat.returncode, 0)
        self.assertEqual(resultat.stdout, "depile=2\ndepile=1\ntaille=0 sommet=vide\n")

    def test_vide_et_croissance(self):
        self.assertEqual(self.executer().stdout, "taille=0 sommet=vide\n")
        resultat = self.executer(*range(100), "pop", -4)
        self.assertEqual(resultat.stdout, "depile=99\ntaille=100 sommet=-4\n")
        self.assertEqual(resultat.returncode, 0)

    def test_sous_debordement_et_parsing(self):
        for arguments in [("pop",), (1, "pop", "pop"), (1, "x"), (1, 1000001)]:
            with self.subTest(arguments=arguments):
                self.assertEqual(self.executer(*arguments).returncode, 2)

if __name__ == "__main__":
    unittest.main()
