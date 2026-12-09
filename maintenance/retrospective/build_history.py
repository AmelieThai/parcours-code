"""Construire une rétrospective explicite sur une branche de préparation.

Seules les dates d’auteur sont pédagogiquement historiques. Les dates de
committer sont conservées à l’instant réel de la reconstruction.
"""

import datetime as dt
import json
import base64
import gzip
import os
from pathlib import Path, PurePosixPath
import subprocess
import sys
import tempfile


def git(root, *args, env=None):
    return subprocess.run(
        ["git", "-C", str(root), *args], check=True, text=True,
        stdout=subprocess.PIPE, env=env,
    ).stdout.strip()


def build(source, payload, plan, run_id, publish=False):
    target = f"retrospective-2018-2026-{run_id}"
    now = dt.datetime.now(dt.timezone.utc)
    seen = set()
    latest = {}
    previous = None
    for item in plan:
        when = dt.datetime.fromisoformat(item["date"])
        if when.tzinfo is None or when > now:
            raise ValueError("Date future ou fuseau manquant.")
        if previous and when < previous:
            raise ValueError("Les étapes doivent être chronologiques.")
        previous = when
        changed = False
        overrides = item.get("contents", {})
        if set(overrides) - set(item["files"]):
            raise ValueError("Instantané hors de la liste des fichiers.")
        for path in item["files"]:
            pure = PurePosixPath(path)
            if pure.is_absolute() or ".." in pure.parts or ".git" in pure.parts:
                raise ValueError(f"Chemin refusé : {path}")
            if path not in payload:
                raise ValueError(f"Chemin absent : {path}")
            content = overrides.get(path, payload[path])
            if path not in latest or latest[path] != content:
                changed = True
            latest[path] = content
            seen.add(path)
        if not changed:
            raise ValueError("Un commit ne doit pas être vide.")
    if seen != set(payload):
        raise ValueError("Le plan doit inclure exactement tous les fichiers.")
    if latest != payload:
        raise ValueError("Les derniers instantanés doivent correspondre au contenu final.")

    # Le worktree partage la configuration de transport du checkout GitHub.
    # Aucune lecture ni copie explicite de jeton n’est nécessaire.
    with tempfile.TemporaryDirectory() as temp:
        work = Path(temp) / "history"
        git(source, "worktree", "add", "--detach", str(work), "HEAD")
        orphan_created = False
        try:
            git(work, "switch", "--orphan", f"build-history-{run_id}")
            orphan_created = True
            git(work, "config", "user.name", "thamagicube")
            git(work, "config", "user.email", "67897196+AmelieThai@users.noreply.github.com")
            for item in plan:
                for relative in item["files"]:
                    path = work / relative
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_text(item.get("contents", {}).get(relative, payload[relative]), encoding="utf-8")
                git(work, "add", "--", *item["files"])
                env = dict(os.environ)
                env.update({
                    "GIT_AUTHOR_NAME": "thamagicube",
                    "GIT_AUTHOR_EMAIL": "67897196+AmelieThai@users.noreply.github.com",
                    "GIT_AUTHOR_DATE": item["date"],
                })
                env.pop("GIT_COMMITTER_DATE", None)
                git(work, "commit", "-m", "Rétrospective pédagogique · " + item["message"],
                    "-m", "Historique reconstitué le 8 décembre 2026 ; date d’auteur associée à une étape d’études.", env=env)
                # Chaque commit ajoute un exercice autonome et son test.
                # Vérifier cet ajout, puis toute la suite une fois à la fin.
                tests = {PurePosixPath(path) for path in item["files"]
                         if PurePosixPath(path).name.startswith("test_") and path.endswith(".py")}
                for path in item["files"]:
                    pure = PurePosixPath(path)
                    if pure.suffix in (".py", ".ml", ".c") and not pure.name.startswith(("test_", "demo_")):
                        candidate = pure.with_name("test_" + pure.stem + ".py")
                        if (work / str(candidate)).is_file():
                            tests.add(candidate)
                for test in sorted(tests):
                    subprocess.run(
                        [sys.executable, "-m", "unittest", test.stem, "-v"],
                        cwd=work / str(test.parent), check=True,
                    )
                for demo in item.get("demos", []):
                    subprocess.run([sys.executable, demo], cwd=work, check=True)
            subprocess.run([sys.executable, "run_tests.py"], cwd=work, check=True)
            count = int(git(work, "rev-list", "--count", "HEAD"))
            if count != len(plan):
                raise ValueError("Nombre de commits inattendu.")
            print(git(work, "log", "--reverse", "--format=%h %aI %cI %s"))
            if publish:
                git(work, "push", "origin", f"HEAD:refs/heads/{target}")
            summary = os.environ.get("GITHUB_STEP_SUMMARY")
            if summary:
                with open(summary, "a", encoding="utf-8") as stream:
                    stream.write(f"## Rétrospective préparée\n\nBranche : `{target}`\n\n{count} commits vérifiés. La branche principale reste inchangée.\n")
            return git(work, "rev-parse", "HEAD")
        finally:
            git(source, "worktree", "remove", "--force", str(work))
            if orphan_created:
                git(source, "branch", "-D", f"build-history-{run_id}")


if __name__ == "__main__":
    source = Path(__file__).resolve().parents[2]
    folder = Path(__file__).resolve().parent
    def read_data(name):
        plain = folder / (name + ".json")
        if plain.exists():
            return json.loads(plain.read_text(encoding="utf-8"))
        parts = sorted(folder.glob(name + ".part*.b64"))
        if parts:
            encoded = "".join(part.read_text(encoding="utf-8") for part in parts)
            return json.loads(gzip.decompress(base64.b64decode(encoded, validate=True)))
        parts = sorted(folder.glob(name + ".part*.txt"))
        if not parts:
            raise RuntimeError("Données absentes : " + name)
        return json.loads("".join(part.read_text(encoding="utf-8") for part in parts))

    payload = read_data("payload")
    plan = read_data("plan")
    build(source, payload, plan, os.environ.get("GITHUB_RUN_ID", "local"), "--publish" in sys.argv)
