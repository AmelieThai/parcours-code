"""Consigne : afficher une heure sur 24 h depuis un total de minutes.
Exemple : formater(1501) == '01:01' ; les jours complets sont ignorés.
"""
def formater(total_minutes):
    if isinstance(total_minutes,bool) or not isinstance(total_minutes,int) or total_minutes < 0:
        raise ValueError('Total entier positif ou nul requis.')
    heures, minutes = divmod(total_minutes % 1440, 60)
    return f'{heures:02}:{minutes:02}'


if __name__ == '__main__':
    print(formater(1501))
