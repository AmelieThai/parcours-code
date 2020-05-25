"""Consigne : appliquer la règle grégorienne des années bissextiles.
Exemple : est_bissextile(2000) == True et est_bissextile(1900) == False.
Années prises en charge : 1 à 9999.
"""
def est_bissextile(annee):
    if isinstance(annee,bool) or not isinstance(annee,int) or not 1<=annee<=9999:
        raise ValueError('Année entière de 1 à 9999 requise.')
    return annee%4==0 and (annee%100!=0 or annee%400==0)


if __name__ == '__main__':
    print(est_bissextile(2000))
