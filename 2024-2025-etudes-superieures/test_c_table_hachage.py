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
        source = Path(__file__).with_name("c_table_hachage.c")
        shutil.copy2(source, cls.dossier / source.name)
        cls.executable = cls.dossier / "c_table_hachage"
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

    def test_collisions_et_doublons(self):
        resultat = self.executer(2054, 1, 2054, 1, 4107)
        self.assertEqual(resultat.returncode, 0)
        self.assertEqual(resultat.stdout, "present=1 distincts=3\n")
        self.assertEqual(self.executer(6160, 1, 2054, 4107).stdout, "present=0 distincts=3\n")

    def test_vide_et_cles_negatives(self):
        self.assertEqual(self.executer(5).stdout, "present=0 distincts=0\n")
        self.assertEqual(self.executer(-5, -5, -5, 0).stdout, "present=1 distincts=2\n")

    def test_invalides(self):
        for arguments in [(), ("x",), (1, "2x"), (1, 1000001), ("999999999999999999999",)]:
            with self.subTest(arguments=arguments):
                self.assertEqual(self.executer(*arguments).returncode, 2)

if __name__ == "__main__":
    unittest.main()
