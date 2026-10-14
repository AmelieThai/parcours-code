"""Consigne : coder un régulateur PID discret avec saturation et anti-windup.

Exemple : PID(2,0,0,-5,5).avancer(4,0.1) retourne 5 (saturation).
L'intégrale est rectangulaire, la dérivée utilise l'erreur précédente ; au
premier appel, elle vaut zéro. Gains non négatifs. Aucun filtre dérivatif
ni garantie de stabilité de la boucle : vérifier le modèle et le pas.
Inspiration générique commande, sans attribution à un cours particulier.
"""
import math


class PID:
    def __init__(self, kp, ki, kd, minimum=-1.0, maximum=1.0):
        if any(not math.isfinite(v) for v in (kp, ki, kd, minimum, maximum)):
            raise ValueError("Les paramètres doivent être finis.")
        if min(kp, ki, kd) < 0 or minimum >= maximum:
            raise ValueError("Gains non négatifs et bornes strictement ordonnées requis.")
        self.kp, self.ki, self.kd = kp, ki, kd
        self.minimum, self.maximum = minimum, maximum
        self.integrale, self.erreur_precedente = 0.0, None

    def avancer(self, erreur, dt):
        if not math.isfinite(erreur) or not math.isfinite(dt) or dt <= 0:
            raise ValueError("Erreur finie et pas de temps positif fini requis.")
        candidate = self.integrale + erreur * dt
        derivee = 0.0 if self.erreur_precedente is None else (erreur - self.erreur_precedente) / dt
        brute = self.kp * erreur + self.ki * candidate + self.kd * derivee
        if not math.isfinite(brute):
            raise ArithmeticError("La commande dépasse la plage numérique.")
        # Intégration conditionnelle : éviter l'accumulation dans le sens saturé.
        if self.minimum <= brute <= self.maximum or brute > self.maximum and erreur < 0 or brute < self.minimum and erreur > 0:
            self.integrale = candidate
        self.erreur_precedente = erreur
        return max(self.minimum, min(self.maximum, brute))


if __name__ == "__main__":
    controleur = PID(1, 0.2, 0, -5, 5)
    print([controleur.avancer(e, 0.1) for e in (3, 2, 1, 0)])
