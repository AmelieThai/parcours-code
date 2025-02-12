"""Petit modèle métier d'inventaire, avec quantités entières et prix en centimes."""
from dataclasses import dataclass, field


def entier_positif(valeur, minimum=0):
    if not isinstance(valeur, int) or isinstance(valeur, bool) or valeur < minimum:
        raise ValueError(f"Un entier supérieur ou égal à {minimum} est attendu.")


@dataclass(frozen=True)
class Article:
    reference: str
    nom: str
    prix_centimes: int

    def __post_init__(self):
        if not self.reference.strip() or not self.nom.strip():
            raise ValueError("Référence et nom sont obligatoires.")
        entier_positif(self.prix_centimes)


@dataclass
class Inventaire:
    _articles: dict = field(default_factory=dict, init=False, repr=False)
    _quantites: dict = field(default_factory=dict, init=False, repr=False)

    def ajouter(self, article, quantite=1):
        entier_positif(quantite, 1)
        existant = self._articles.get(article.reference)
        if existant is not None and existant != article:
            raise ValueError("Cette référence désigne déjà un autre article.")
        self._articles[article.reference] = article
        self._quantites[article.reference] = self._quantites.get(article.reference, 0) + quantite

    def retirer(self, reference, quantite=1):
        entier_positif(quantite, 1)
        if reference not in self._articles:
            raise KeyError(reference)
        if self._quantites[reference] < quantite:
            raise ValueError("Stock insuffisant.")
        self._quantites[reference] -= quantite

    def quantite(self, reference):
        return self._quantites[reference]  # KeyError explicite si référence inconnue

    def valeur_centimes(self):
        return sum(self._articles[ref].prix_centimes * q for ref, q in self._quantites.items())


if __name__ == "__main__":
    stock = Inventaire()
    stock.ajouter(Article("PLA-BLANC", "Bobine PLA blanche", 1990), 3)
    stock.retirer("PLA-BLANC")
    print(stock.quantite("PLA-BLANC"), stock.valeur_centimes())  # 2 3980
