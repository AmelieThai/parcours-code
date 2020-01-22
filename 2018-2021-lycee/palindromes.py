"""Tester un palindrome en ignorant casse, accents et signes non alphanumériques.

Consigne : normaliser les accents, garder lettres et chiffres, comparer à l'envers.
La chaîne vide est un palindrome. Exemple : est_palindrome("Été !") == True.
"""
import unicodedata


def est_palindrome(texte):
    if not isinstance(texte, str):
        raise ValueError("Le texte doit être une chaîne.")
    normalise = unicodedata.normalize("NFKD", texte.casefold())
    caracteres = ''.join(c for c in normalise if c.isalnum())
    return caracteres == caracteres[::-1]


if __name__ == "__main__":
    print(est_palindrome("Ésope reste ici et se repose"))
