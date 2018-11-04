"""Consigne : tester si un entier est divisible par un diviseur non nul.
Exemple : est_divisible(42,7) == True. Les entiers signés sont acceptés.
"""
def est_divisible(n,diviseur):
    if any(isinstance(x,bool) or not isinstance(x,int) for x in (n,diviseur)) or diviseur==0:
        raise ValueError('Deux entiers et un diviseur non nul requis.')
    return n%diviseur==0


if __name__ == '__main__':
    print(est_divisible(42,7))
