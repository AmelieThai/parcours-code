from pathlib import Path
import os
import shutil
import subprocess
import sys
import tempfile
import unittest


class AtelierTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temp.cleanup)
        directory = Path(cls.temp.name)
        filename = 'atelier_fft_radix2.py'
        shutil.copy2(Path(__file__).with_name(filename), directory / filename)
        cls.source = directory / filename

    def lancer(self, arguments):
        return subprocess.run([sys.executable, str(self.source)] + arguments, cwd=self.temp.name,
                              text=True, capture_output=True)

    def test_01_base(self):
        for arguments, code, output in [(['base', '1', '0', '0', '0'], 0, '1.000000,0.000000 1.000000,0.000000 1.000000,0.000000 1.000000,0.000000\n')]:
            with self.subTest(arguments=arguments):
                result = self.lancer(arguments)
                self.assertEqual(result.returncode, code, result.stderr)
                if output is not None: self.assertEqual(result.stdout, output)
                if code: self.assertIn("Erreur", result.stderr)

    def test_02_base(self):
        for arguments, code, output in [(['base', '2'], 0, '2.000000,0.000000\n'), (['base', '1', '2', '3'], 2, None)]:
            with self.subTest(arguments=arguments):
                result = self.lancer(arguments)
                self.assertEqual(result.returncode, code, result.stderr)
                if output is not None: self.assertEqual(result.stdout, output)
                if code: self.assertIn("Erreur", result.stderr)

    def test_03_extension(self):
        for arguments, code, output in [(['extension', '1', '1', '1', '1'], 0, '1.000000,0.000000 0.000000,0.000000 0.000000,0.000000 0.000000,0.000000\n')]:
            with self.subTest(arguments=arguments):
                result = self.lancer(arguments)
                self.assertEqual(result.returncode, code, result.stderr)
                if output is not None: self.assertEqual(result.stdout, output)
                if code: self.assertIn("Erreur", result.stderr)

    def test_04_extension(self):
        for arguments, code, output in [(['extension', '2'], 0, '2.000000,0.000000\n'), (['extension'], 2, None)]:
            with self.subTest(arguments=arguments):
                result = self.lancer(arguments)
                self.assertEqual(result.returncode, code, result.stderr)
                if output is not None: self.assertEqual(result.stdout, output)
                if code: self.assertIn("Erreur", result.stderr)

if __name__ == "__main__":
    unittest.main()
