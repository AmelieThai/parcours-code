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
        source=Path(__file__).with_name("atelier_c_parsing_csv.c")
        shutil.copy2(source,cls.dossier/source.name)
        cls.executable=cls.dossier/"atelier_c_parsing_csv"
        resultat=subprocess.run(["cc","-std=c11","-Wall","-Wextra","-Werror","-pedantic",source.name,"-o",str(cls.executable)],cwd=cls.dossier,text=True,capture_output=True)
        if resultat.returncode:
            raise AssertionError(resultat.stdout+resultat.stderr)

    def executer(self,*arguments):
        return subprocess.run([str(self.executable),*(str(x) for x in arguments)],cwd=self.dossier,text=True,capture_output=True)

    def test_01_base_reference(self):
        for arguments,attendu in [(('compter', 'a,"b,c"'), 'champs=2\n'), (('compter', ''), 'champs=1\n')]:
            with self.subTest(arguments=arguments):
                r=self.executer(*arguments)
                self.assertEqual(r.returncode,0,r.stderr)
                self.assertEqual(r.stdout,attendu)

    def test_02_base_erreurs(self):
        for arguments in [('compter', '"a')]:
            with self.subTest(arguments=arguments):
                self.assertEqual(self.executer(*arguments).returncode,2)

    def test_03_extension_reference(self):
        for arguments,attendu in [(('longueurs', '"a""b",x,'), '3,1,0\n'), (('longueurs', ','), '0,0\n')]:
            with self.subTest(arguments=arguments):
                r=self.executer(*arguments)
                self.assertEqual(r.returncode,0,r.stderr)
                self.assertEqual(r.stdout,attendu)

    def test_04_extension_erreurs(self):
        for arguments in [('longueurs', 'a"b')]:
            with self.subTest(arguments=arguments):
                self.assertEqual(self.executer(*arguments).returncode,2)


if __name__ == "__main__":
    unittest.main()
