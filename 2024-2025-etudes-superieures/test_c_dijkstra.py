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
        source = Path(__file__).with_name("c_dijkstra.c")
        shutil.copy2(source, cls.dossier / source.name)
        cls.executable = cls.dossier / "c_dijkstra"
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

    def test_detour_pondere_et_inaccessible(self):
        resultat = self.executer(4, 0, "0:1:9", "0:2:1", "2:1:2")
        self.assertEqual(resultat.returncode, 0)
        self.assertEqual(resultat.stdout, "distances=0,3,1,inf\n")

    def test_poids_nul_doublons_et_orientation(self):
        self.assertEqual(self.executer(3, 0, "0:1:4", "0:1:0", "1:2:2").stdout,
                         "distances=0,0,2\n")
        self.assertEqual(self.executer(2, 1, "0:1:3").stdout, "distances=inf,0\n")
        self.assertEqual(self.executer(1, 0).stdout, "distances=0\n")

    def test_poids_et_format_invalides(self):
        for arguments in [(), (0, 0), (3, 3), (3, 0, "0:1:-1"), (3, 0, "0:1:1000001"),
                          (3, 0, "0:1"), (3, 0, "0:1:2x"), (3, 0, "0:3:1")]:
            with self.subTest(arguments=arguments):
                self.assertEqual(self.executer(*arguments).returncode, 2)

if __name__ == "__main__":
    unittest.main()
