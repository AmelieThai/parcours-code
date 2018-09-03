"""Exécuter les tests des étapes présentes dans des processus indépendants."""

from pathlib import Path
import subprocess
import sys


def main() -> int:
    root = Path(__file__).resolve().parent
    folders = sorted(p for p in root.iterdir() if p.is_dir() and p.name[:4].isdigit())
    failures = 0
    count = 0
    for folder in folders:
        if not any(folder.glob("test_*.py")):
            continue
        count += 1
        print(f"\n=== {folder.name} ===", flush=True)
        result = subprocess.run(
            [sys.executable, "-m", "unittest", "discover", "-s", ".", "-p", "test_*.py", "-v"],
            cwd=folder,
            check=False,
        )
        failures += result.returncode != 0
    if not count:
        print("Aucun exercice ajouté à cette étape de l’historique.", flush=True)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
