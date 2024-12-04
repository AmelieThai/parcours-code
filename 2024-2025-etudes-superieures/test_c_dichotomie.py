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
        source = Path(__file__).with_name("c_dichotomie.c")
        shutil.copy2(source, cls.dossier / source.name)
        cls.executable = cls.dossier / "c_dichotomie"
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

    def test_premiere_occurrence(self):
        resultat = self.executer(4, 1, 4, 4, 9)
        self.assertEqual(resultat.returncode, 0)
        self.assertEqual(resultat.stdout, "indice=1\n")

    def test_absence_vide_et_extremites(self):
        self.assertEqual(self.executer(5).stdout, "indice=-1\n")
        self.assertEqual(self.executer(5, 1, 4, 9).stdout, "indice=-1\n")
        self.assertEqual(self.executer(1, 1, 4, 9).stdout, "indice=0\n")
        self.assertEqual(self.executer(9, 1, 4, 9).stdout, "indice=2\n")

    def test_precondition_et_parsing(self):
        for arguments in [(), (1, 3, 2), ("x",), (1, 1, "2x"), (1000001,)]:
            with self.subTest(arguments=arguments):
                self.assertEqual(self.executer(*arguments).returncode, 2)

if __name__ == "__main__":
    unittest.main()
