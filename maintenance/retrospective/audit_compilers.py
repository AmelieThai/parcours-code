"""Vérifier toutes les versions C et OCaml avant de reconstruire l’historique."""
import base64
import gzip
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import tempfile


def read_data(folder, name):
    plain = folder / (name + ".json")
    if plain.exists():
        return json.loads(plain.read_text(encoding="utf-8"))
    encoded = "".join(p.read_text() for p in sorted(folder.glob(name + ".part*.b64")))
    return json.loads(gzip.decompress(base64.b64decode(encoded, validate=True)))


def main():
    folder = Path(__file__).resolve().parent
    payload, plan = read_data(folder, "payload"), read_data(folder, "plan")
    versions = {}
    for path, content in payload.items():
        if Path(path).suffix in (".c", ".ml"):
            versions[(path, hashlib.sha256(content.encode()).hexdigest())] = content
    for step in plan:
        for path, content in step.get("contents", {}).items():
            if Path(path).suffix in (".c", ".ml"):
                versions[(path, hashlib.sha256(content.encode()).hexdigest())] = content
    failures = []
    for (path, digest), content in versions.items():
        suffix = Path(path).suffix
        compiler = shutil.which("cc" if suffix == ".c" else "ocamlc")
        if not compiler:
            raise RuntimeError("Compilateur absent pour " + suffix)
        with tempfile.TemporaryDirectory() as temporary:
            temp = Path(temporary)
            source = temp / Path(path).name
            source.write_text(content, encoding="utf-8")
            flags = ["-std=c11", "-Wall", "-Wextra", "-Werror", "-pedantic"] if suffix == ".c" else []
            result = subprocess.run([compiler, *flags, source.name, "-o", str(temp / "programme")], cwd=temp, capture_output=True, text=True)
            if result.returncode:
                failures.append((path, digest[:8], result.stderr))
    for path, digest, error in failures:
        print(f"ERREUR {path} [{digest}]\n{error}")
    print(f"{len(versions)} versions compilées, {len(failures)} erreur(s).")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
