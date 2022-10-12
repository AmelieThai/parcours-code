"""Résoudre Ax=b par élimination de Gauss avec pivot partiel."""


def resoudre(matrice, second_membre, tolerance=1e-12):
    """Retourne x sans modifier les entrées ; rejette les pivots quasi nuls.

    La tolérance est absolue : ce solveur pédagogique suppose des données
    raisonnablement mises à l'échelle. Il ne remplace pas une bibliothèque
    de calcul scientifique pour les systèmes mal conditionnés.
    """
    n = len(matrice)
    if n == 0 or len(second_membre) != n or any(len(ligne) != n for ligne in matrice):
        raise ValueError("Il faut une matrice carrée non vide et un vecteur compatible.")
    if tolerance <= 0:
        raise ValueError("La tolérance doit être strictement positive.")
    a = [list(map(float, ligne)) + [float(b)] for ligne, b in zip(matrice, second_membre)]
    for colonne in range(n):
        pivot = max(range(colonne, n), key=lambda i: abs(a[i][colonne]))
        if abs(a[pivot][colonne]) <= tolerance:
            raise ValueError("Système singulier ou pivot trop petit.")
        a[colonne], a[pivot] = a[pivot], a[colonne]
        for i in range(colonne + 1, n):
            facteur = a[i][colonne] / a[colonne][colonne]
            a[i][colonne] = 0.0
            for j in range(colonne + 1, n + 1):
                a[i][j] -= facteur * a[colonne][j]
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        reste = sum(a[i][j] * x[j] for j in range(i + 1, n))
        x[i] = (a[i][n] - reste) / a[i][i]
    return x


if __name__ == "__main__":
    print(resoudre([[0, 2], [1, 3]], [4, 7]))  # [1.0, 2.0]
