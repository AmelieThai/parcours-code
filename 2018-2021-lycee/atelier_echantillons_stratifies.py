"""Consigne : répartir n places proportionnellement par plus forts restes.
Exemple : quotas({'A':6,'B':4},5) == {'A':3,'B':2}. Égalités : ordre du dictionnaire.
"""
def quotas(effectifs,n):
    if not isinstance(effectifs,dict) or any(isinstance(x,bool) or not isinstance(x,int) or x<0 for x in effectifs.values()):
        raise ValueError('Dictionnaire d’effectifs entiers non négatifs requis.')
    total=sum(effectifs.values())
    if isinstance(n,bool) or not isinstance(n,int) or not 0<=n<=total:
        raise ValueError('Taille entière entre zéro et l’effectif total requise.')
    if total==0: return {cle:0 for cle in effectifs}
    resultats={}; restes=[]
    for index,(cle,effectif) in enumerate(effectifs.items()):
        quotient,reste=divmod(n*effectif,total)
        resultats[cle]=quotient; restes.append((-reste,index,cle))
    for _,_,cle in sorted(restes)[:n-sum(resultats.values())]: resultats[cle]+=1
    return resultats


if __name__ == '__main__':
    print(quotas({'A':6,'B':4},5))
