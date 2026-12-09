"""Estimation Monte-Carlo d'une probabilité de succès de Bernoulli."""
from dataclasses import dataclass
import math
import random


@dataclass(frozen=True)
class Estimation:
    succes: int
    essais: int

    @property
    def frequence(self):
        return self.succes / self.essais


def simuler_succes(probabilite, essais, graine=42):
    """Utilise un générateur local : la graine rend l'expérience reproductible."""
    if not math.isfinite(probabilite) or not 0 <= probabilite <= 1:
        raise ValueError("La probabilité doit être comprise entre 0 et 1.")
    if not isinstance(essais, int) or isinstance(essais, bool) or essais < 1:
        raise ValueError("Le nombre d'essais doit être un entier positif.")
    generateur = random.Random(graine)
    succes = sum(generateur.random() < probabilite for _ in range(essais))
    return Estimation(succes, essais)


if __name__ == "__main__":
    print(simuler_succes(0.3, 10000, graine=42))
