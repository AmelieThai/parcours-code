"""Compter des mots en ignorant la casse et la ponctuation extérieure.

Consigne : reconnaître les lettres Unicode et conserver une apostrophe interne.
Les chiffres et underscores ne font pas partie d'un mot ; les traits d'union
séparent les mots. Exemple : frequences("Chat, chat !") == {"chat": 2}.
"""
from collections import Counter
import re


def frequences(texte):
    if not isinstance(texte, str):
        raise ValueError("Le texte doit être une chaîne.")
    mots = re.findall(r"[^\W\d_]+(?:['’][^\W\d_]+)?", texte.casefold())
    return dict(Counter(mots))


if __name__ == "__main__":
    print(frequences("L'école crée des idées, des idées nouvelles."))
