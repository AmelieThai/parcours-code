"""Exercice 2 : écrire une fonction avec des conditions."""


def tarif_billet(age: int) -> int:
    """Renvoie un tarif fictif : gratuit avant 6 ans, 7 € avant 18, puis 12 €.

    Un âge doit être un entier positif ou nul. Les booléens sont refusés.
    """
    if isinstance(age, bool) or not isinstance(age, int) or age < 0:
        raise ValueError("L'âge doit être un entier positif ou nul.")
    if age < 6:
        return 0
    if age < 18:
        return 7
    return 12


if __name__ == "__main__":
    for age in (5, 6, 17, 18):
        print(f"À {age} ans : {tarif_billet(age)} €")
