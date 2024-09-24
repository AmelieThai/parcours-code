from pathlib import Path
import shutil
import struct
import subprocess
import tempfile
import unittest


class AtelierCTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temporaire=tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temporaire.cleanup)
        cls.dossier=Path(cls.temporaire.name)
        source=Path(__file__).with_name("atelier_c_matrices.c")
        shutil.copy2(source,cls.dossier/source.name)
        cls.executable=cls.dossier/"atelier_c_matrices"
        resultat=subprocess.run(["cc","-std=c11","-Wall","-Wextra","-Werror","-pedantic",source.name,"-o",str(cls.executable)],cwd=cls.dossier,text=True,capture_output=True)
        if resultat.returncode:
            raise AssertionError(resultat.stdout+resultat.stderr)

    def executer(self,*arguments):
        return subprocess.run([str(self.executable),*(str(x) for x in arguments)],cwd=self.dossier,text=True,capture_output=True)

    def test_01_base_reference(self):
        for arguments,attendu in [(('trace', 2, 1, 2, 3, 4), 'trace=5\n'), (('trace', 1, -7), 'trace=-7\n')]:
            with self.subTest(arguments=arguments):
                r=self.executer(*arguments)
                self.assertEqual(r.returncode,0,r.stderr)
                self.assertEqual(r.stdout,attendu)

    def test_02_base_erreurs(self):
        for arguments in [('trace', 0), ('trace', 2, 1)]:
            with self.subTest(arguments=arguments):
                self.assertEqual(self.executer(*arguments).returncode,2)

    def test_03_extension_reference(self):
        for arguments,attendu in [(('transpose', 2, 1, 2, 3, 4), '1,3\n2,4\n'), (('transpose', 1, 9), '9\n')]:
            with self.subTest(arguments=arguments):
                r=self.executer(*arguments)
                self.assertEqual(r.returncode,0,r.stderr)
                self.assertEqual(r.stdout,attendu)

    def test_04_extension_erreurs(self):
        for arguments in [('transpose', 9), ('transpose', 1, 'x')]:
            with self.subTest(arguments=arguments):
                self.assertEqual(self.executer(*arguments).returncode,2)


if __name__ == "__main__":
    unittest.main()
