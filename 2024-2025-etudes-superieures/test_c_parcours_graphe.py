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
        source = Path(__file__).with_name("c_parcours_graphe.c")
        shutil.copy2(source, cls.dossier / source.name)
        cls.executable = cls.dossier / "c_parcours_graphe"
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

    def test_distances_et_cycle(self):
        resultat = self.executer(5, 0, "0:1", "1:2", "2:0", "2:3")
        self.assertEqual(resultat.returncode, 0)
        self.assertEqual(resultat.stdout, "distances=0,1,1,2,-1\n")

    def test_singleton_et_non_oriente(self):
        self.assertEqual(self.executer(1, 0).stdout, "distances=0\n")
        self.assertEqual(self.executer(3, 2, "0:1", "1:2").stdout, "distances=2,1,0\n")
        self.assertEqual(self.executer(3, 0).stdout, "distances=0,-1,-1\n")

    def test_bornes_et_format(self):
        for arguments in [(), (0, 0), (65, 0), (3, 3), (3, 0, "0:3"),
                          (3, 0, "0:"), (3, 0, "0:1:x"), (3, 0, "-1:2")]:
            with self.subTest(arguments=arguments):
                self.assertEqual(self.executer(*arguments).returncode, 2)

if __name__ == "__main__":
    unittest.main()
