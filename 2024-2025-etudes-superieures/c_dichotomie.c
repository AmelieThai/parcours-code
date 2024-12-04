/* Révisions MPI en candidat libre pendant les études supérieures.
 * Consigne : chercher la première occurrence d'une cible par dichotomie.
 * Exemple : ./c_dichotomie 4 1 4 4 9 -> indice=1
 * La liste doit être triée ; cette précondition est vérifiée par la CLI.
 * Recherche O(log n), vérification préalable O(n), au plus 1000 éléments.
 */
#include <errno.h>
#include <stdio.h>
#include <stdlib.h>

static int lire_entier(const char *texte, int *resultat)
{
    char *fin;
    long valeur;
    errno = 0;
    valeur = strtol(texte, &fin, 10);
    if (errno != 0 || fin == texte || *fin != '\0' || valeur < -1000000L || valeur > 1000000L) return 0;
    *resultat = (int)valeur;
    return 1;
}

static long chercher_premiere(const int *valeurs, size_t taille, int cible)
{
    size_t gauche = 0, droite = taille;
    while (gauche < droite) {
        size_t milieu = gauche + (droite - gauche) / 2;
        if (valeurs[milieu] < cible) gauche = milieu + 1;
        else droite = milieu;
    }
    return gauche < taille && valeurs[gauche] == cible ? (long)gauche : -1;
}

int main(int argc, char **argv)
{
    int valeurs[1000], cible, i;
    size_t taille;
    if (argc < 2 || argc > 1002 || !lire_entier(argv[1], &cible)) {
        fputs("usage: c_dichotomie cible [liste triee], entiers bornes\n", stderr);
        return 2;
    }
    taille = (size_t)(argc - 2);
    for (i = 2; i < argc; ++i) {
        if (!lire_entier(argv[i], &valeurs[i - 2]) || (i > 2 && valeurs[i - 3] > valeurs[i - 2])) {
            fputs("liste invalide, non triee ou hors limites\n", stderr);
            return 2;
        }
    }
    printf("indice=%ld\n", chercher_premiere(valeurs, taille, cible));
    return 0;
}
