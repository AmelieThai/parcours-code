"""Consigne : afficher une heure sur 24 h depuis un total de minutes.
Exemple : formater(1501) == '01:01' ; les jours complets sont ignorés.
"""
def formater(total_minutes):
    if isinstance(total_minutes,bool) or not isinstance(total_minutes,int) or total_minutes < 0:
        raise ValueError('Total entier positif ou nul requis.')
    heures, minutes = divmod(total_minutes % 1440, 60)
    return f'{heures:02}:{minutes:02}'


def ecart_minutes(debut, fin):
    """Durée de début à fin, en avançant de moins de 24 h ; heures égales -> 0."""
    def lire(texte):
        if not isinstance(texte,str) or len(texte)!=5 or texte[2]!=':' or not (texte[:2]+texte[3:]).isascii() or not (texte[:2]+texte[3:]).isdigit():
            raise ValueError('Heure HH:MM requise.')
        h,m=int(texte[:2]),int(texte[3:])
        if h>=24 or m>=60: raise ValueError('Heure hors limites.')
        return 60*h+m
    return (lire(fin)-lire(debut)) % 1440


if __name__ == '__main__':
    print(formater(1501))
