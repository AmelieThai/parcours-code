"""Construire une rétrospective explicite sur une branche de préparation.

Seules les dates d’auteur sont pédagogiquement historiques. Les dates de
committer sont conservées à l’instant réel de la reconstruction.
"""

import datetime as dt
import json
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
    previous = None
    for item in plan:
        when = dt.datetime.fromisoformat(item["date"])
        if when.tzinfo is None or when > now:
            raise ValueError("Date future ou fuseau manquant.")
        if previous and when < previous:
            raise ValueError("Les étapes doivent être chronologiques.")
        previous = when
        for path in item["files"]:
            pure = PurePosixPath(path)
            if pure.is_absolute() or ".." in pure.parts or ".git" in pure.parts:
                raise ValueError(f"Chemin refusé : {path}")
            if path not in payload or path in seen:
                raise ValueError(f"Chemin absent ou déjà ajouté : {path}")
            seen.add(path)
    if seen != set(payload):
        raise ValueError("Le plan doit inclure exactement tous les fichiers.")

    # Le worktree partage la configuration de transport du checkout GitHub.
    # Aucune lecture ni copie explicite de jeton n’est nécessaire.
    with tempfile.TemporaryDirectory() as temp:
        work = Path(temp) / "history"
        git(source, "worktree", "add", "--detach", str(work), "HEAD")
        try:
            git(work, "switch", "--orphan", f"build-history-{run_id}")
            git(work, "config", "user.name", "thamagicube")
            git(work, "config", "user.email", "67897196+AmelieThai@users.noreply.github.com")
            for item in plan:
                for relative in item["files"]:
                    path = work / relative
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_text(payload[relative], encoding="utf-8")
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
                tests = [PurePosixPath(path) for path in item["files"]
                         if PurePosixPath(path).name.startswith("test_") and path.endswith(".py")]
                for test in tests:
                    subprocess.run(
                        [sys.executable, "-m", "unittest", test.stem, "-v"],
                        cwd=work / str(test.parent), check=True,
                    )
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


if __name__ == "__main__":
    source = Path(__file__).resolve().parents[2]
    folder = Path(__file__).resolve().parent
    payload_path = folder / "payload.json"
    if payload_path.exists():
        payload_text = payload_path.read_text(encoding="utf-8")
    else:
        parts = sorted(folder.glob("payload.part*.txt"))
        if not parts:
            raise RuntimeError("Contenu de la rétrospective absent.")
        payload_text = "".join(part.read_text(encoding="utf-8") for part in parts)
    payload = json.loads(payload_text)
    plan = json.loads((folder / "plan.json").read_text(encoding="utf-8"))
    build(source, payload, plan, os.environ.get("GITHUB_RUN_ID", "local"), "--publish" in sys.argv)
