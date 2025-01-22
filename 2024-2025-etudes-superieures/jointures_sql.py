"""Consigne : produire une synthèse clients par jointure externe SQLite.

Exemple : synthese([(1,'A'),(2,'B')], [(1,100),(1,50)]) conserve B
avec zéro commande et agrège A à 150 centimes. Les valeurs sont paramétrées.
"""
import sqlite3


def synthese(clients, commandes):
    clients, commandes = list(clients), list(commandes)
    if any(isinstance(total, bool) or not isinstance(total, int) or total < 0 for _, total in commandes):
        raise ValueError("Chaque montant doit être un entier de centimes non négatif.")
    connexion = sqlite3.connect(":memory:")
    try:
        connexion.execute("PRAGMA foreign_keys = ON")
        connexion.execute("CREATE TABLE clients(id INTEGER PRIMARY KEY, nom TEXT NOT NULL)")
        connexion.execute("CREATE TABLE commandes(id INTEGER PRIMARY KEY, client INTEGER REFERENCES clients(id), montant INTEGER NOT NULL)")
        with connexion:
            connexion.executemany("INSERT INTO clients(id, nom) VALUES (?, ?)", clients)
            connexion.executemany("INSERT INTO commandes(client, montant) VALUES (?, ?)", commandes)
        return connexion.execute("""
            SELECT c.id, c.nom, COUNT(o.id), COALESCE(SUM(o.montant), 0)
            FROM clients AS c LEFT JOIN commandes AS o ON o.client = c.id
            GROUP BY c.id, c.nom ORDER BY c.id
        """).fetchall()
    finally:
        connexion.close()


if __name__ == "__main__":
    print(synthese([(1, "Atelier"), (2, "Studio")], [(1, 100), (1, 50)]))
