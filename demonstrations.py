"""Compiler si nécessaire et vérifier un exemple documenté du parcours."""
from pathlib import Path
import json
import shutil
import subprocess
import sys
import tempfile


def run_example(fixture_path):
    fixture_path = Path(fixture_path).resolve()
    example = json.loads(fixture_path.read_text(encoding="utf-8"))
    source = fixture_path.parent / example["source"]
    if source.parent != fixture_path.parent or not source.is_file():
        raise ValueError("La source doit être un fichier du même dossier.")
    arguments = list(map(str, example.get("args", [])))
    with tempfile.TemporaryDirectory() as temp:
        folder = Path(temp)
        copied = folder / source.name
        shutil.copyfile(source, copied)
        if source.suffix == ".py":
            command = [sys.executable, str(copied), *arguments]
        elif source.suffix in (".c", ".ml"):
            compiler = shutil.which("cc" if source.suffix == ".c" else "ocamlc")
            if not compiler:
                raise RuntimeError("Compilateur absent pour " + source.suffix)
            binary = folder / "programme"
            flags = ["-std=c11", "-Wall", "-Wextra", "-Werror", "-pedantic"] if source.suffix == ".c" else []
            subprocess.run([compiler, *flags, copied.name, "-o", str(binary)], cwd=folder, check=True, capture_output=True, text=True)
            command = [str(binary), *arguments]
        else:
            raise ValueError("Langage non pris en charge.")
        result = subprocess.run(command, cwd=folder, check=True, capture_output=True, text=True, timeout=30)
    if result.stdout.rstrip("\n") != example["expected_stdout"].rstrip("\n"):
        raise AssertionError(f"Exemple différent du résultat attendu : {fixture_path.name}\n{result.stdout!r}")
    print(result.stdout, end="" if result.stdout.endswith("\n") else "\n")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage : python3 demonstrations.py chemin/exemple.json")
    run_example(sys.argv[1])
