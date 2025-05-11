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
        source=Path(__file__).with_name("atelier_c_fichiers_binaires.c")
        shutil.copy2(source,cls.dossier/source.name)
        cls.executable=cls.dossier/"atelier_c_fichiers_binaires"
        resultat=subprocess.run(["cc","-std=c11","-Wall","-Wextra","-Werror","-pedantic",source.name,"-o",str(cls.executable)],cwd=cls.dossier,text=True,capture_output=True)
        if resultat.returncode:
            raise AssertionError(resultat.stdout+resultat.stderr)

    def executer(self,*arguments):
        return subprocess.run([str(self.executable),*(str(x) for x in arguments)],cwd=self.dossier,text=True,capture_output=True)

    def test_01_base_format_portable(self):
        r=self.executer('ecrire','valeurs.bin',-2,4)
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertEqual((self.dossier/'valeurs.bin').read_bytes(),struct.pack('<ii',-2,4))

    def test_02_base_validation(self):
        self.assertEqual(self.executer('ecrire','x.bin','abc').returncode,2)
        self.assertEqual(self.executer('ecrire','absent/donnees.bin',1).returncode,2)

    def test_03_extension_lecture(self):
        (self.dossier/'demo.bin').write_bytes(struct.pack('<ii',-2,4))
        r=self.executer('lire','demo.bin')
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertEqual(r.stdout,'-2,4\n')

    def test_04_extension_bloc_tronque(self):
        (self.dossier/'court.bin').write_bytes(b'abc')
        self.assertEqual(self.executer('lire','court.bin').returncode,2)
        self.assertEqual(self.executer('lire','inexistant.bin').returncode,2)


if __name__ == "__main__":
    unittest.main()
