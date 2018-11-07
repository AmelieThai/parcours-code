"""Consigne : tester si un entier est divisible par un diviseur non nul.
Exemple : est_divisible(42,7) == True. Les entiers signés sont acceptés.
"""
def est_divisible(n,diviseur):
    if any(isinstance(x,bool) or not isinstance(x,int) for x in (n,diviseur)) or diviseur==0:
        raise ValueError('Deux entiers et un diviseur non nul requis.')
    return n%diviseur==0


def par_tous(n,diviseurs):
    """Sans diviseur, la propriété est vraie ; valider même après un échec."""
    est_divisible(n,1)
    resultats=[est_divisible(n,d) for d in diviseurs]
    return all(resultats)


if __name__ == '__main__':
    print(est_divisible(42,7))
