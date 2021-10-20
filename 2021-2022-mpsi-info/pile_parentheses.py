"""Consigne : vérifier l'imbrication de (), [] et {} dans une chaîne.

Exemple : bien_parenthese('f([1,2])') est True, '([)]' est False.
Les autres caractères sont ignorés ; les guillemets ne sont pas analysés.
"""


def bien_parenthese(texte):
    if not isinstance(texte,str):
        raise TypeError("Le texte doit être une chaîne.")
    fermants={')':'(',']':'[','}':'{'}
    pile=[]
    for caractere in texte:
        if caractere in '([{':
            pile.append(caractere)
        elif caractere in fermants:
            if not pile or pile.pop() != fermants[caractere]:
                return False
    return not pile


if __name__ == '__main__':
    for exemple in ['f([1,2])','([)]','({[]})']:
        print(exemple,bien_parenthese(exemple))
