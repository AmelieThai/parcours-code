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
        source = Path(__file__).with_name("c_pointeurs.c")
        shutil.copy2(source, cls.dossier / source.name)
        cls.executable = cls.dossier / "c_pointeurs"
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

    def test_echange_reference(self):
        resultat = self.executer(4, -2)
        self.assertEqual(resultat.returncode, 0)
        self.assertEqual(resultat.stdout, "a=-2 b=4\n")

    def test_egalite_zero_et_bornes(self):
        self.assertEqual(self.executer(0, 0).stdout, "a=0 b=0\n")
        self.assertEqual(self.executer(-1000000, 1000000).stdout,
                         "a=1000000 b=-1000000\n")

    def test_erreurs(self):
        for arguments in [(), (1,), (1, 2, 3), ("2x", 3), ("99999999999999999999999", 0)]:
            with self.subTest(arguments=arguments):
                self.assertEqual(self.executer(*arguments).returncode, 2)

if __name__ == "__main__":
    unittest.main()
