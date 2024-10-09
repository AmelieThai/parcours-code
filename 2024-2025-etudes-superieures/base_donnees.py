"""SQLite : schéma, transactions et valeurs passées comme paramètres."""

import sqlite3


def initialiser(connexion):
    with connexion:
        connexion.execute("""
            CREATE TABLE IF NOT EXISTS livres (
                id INTEGER PRIMARY KEY,
                titre TEXT NOT NULL,
                auteur TEXT NOT NULL,
                lu INTEGER NOT NULL DEFAULT 0 CHECK (lu IN (0, 1))
            )
        """)


def ajouter(connexion, titre, auteur):
    if not titre.strip() or not auteur.strip():
        raise ValueError("Le titre et l'auteur ne peuvent pas être vides.")
    with connexion:
        curseur = connexion.execute(
            "INSERT INTO livres (titre, auteur) VALUES (?, ?)", (titre, auteur)
        )
    return curseur.lastrowid


def marquer_lu(connexion, identifiant):
    with connexion:
        curseur = connexion.execute("UPDATE livres SET lu = 1 WHERE id = ?", (identifiant,))
        if curseur.rowcount != 1:
            raise LookupError("Livre introuvable.")


def chercher_auteur(connexion, auteur):
    return connexion.execute(
        "SELECT id, titre, auteur, lu FROM livres WHERE auteur = ? ORDER BY titre, id",
        (auteur,),
    ).fetchall()


if __name__ == "__main__":
    connexion = sqlite3.connect(":memory:")
    try:
        initialiser(connexion)
        numero = ajouter(connexion, "Le Petit Prince", "Antoine de Saint-Exupéry")
        marquer_lu(connexion, numero)
        print(chercher_auteur(connexion, "Antoine de Saint-Exupéry"))
    finally:
        connexion.close()
