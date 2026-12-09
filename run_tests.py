"""Lance les tests des trois étapes dans des processus indépendants."""

from pathlib import Path
import subprocess
import sys


def main() -> int:
    root = Path(__file__).resolve().parent
    failures = 0
    for name in ("01-lycee", "02-post-bac", "03-cycle-ingenieur"):
        folder = root / name
        if not any(folder.glob("test*.py")):
            print(f"Tests absents : {name}", flush=True)
            failures += 1
            continue
        print(f"\n=== {name} ===", flush=True)
        result = subprocess.run(
            [sys.executable, "-m", "unittest", "discover", "-s", ".", "-p", "test*.py", "-v"],
            cwd=folder,
            check=False,
        )
        failures += result.returncode != 0
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
