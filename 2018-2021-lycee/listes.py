"""Exercice 3 : parcourir une liste sans modifier la liste de départ."""


def relever_notes(notes: list[float], bonus: float) -> list[float]:
    """Ajoute un bonus non négatif aux notes, en plafonnant le résultat à 20."""
    if bonus < 0:
        raise ValueError("Le bonus ne peut pas être négatif.")
    resultat = []
    for note in notes:
        if not 0 <= note <= 20:
            raise ValueError("Chaque note doit être comprise entre 0 et 20.")
        resultat.append(min(20, note + bonus))
    return resultat


if __name__ == "__main__":
    notes = [8, 12.5, 19]
    print("Avant :", notes)
    print("Après :", relever_notes(notes, 2))
