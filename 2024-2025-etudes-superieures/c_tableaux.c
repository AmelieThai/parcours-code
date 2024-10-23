/* Révisions MPI en candidat libre pendant les études supérieures.
 * Consigne : calculer somme, minimum et maximum d'un tableau d'entiers.
 * Exemple : ./c_tableaux 2 -5 9 -> somme=6 min=-5 max=9
 * Au plus 1000 valeurs, chacune entre -1000000 et 1000000.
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
    if (errno != 0 || fin == texte || *fin != '\0' || valeur < -1000000L || valeur > 1000000L) {
        return 0;
    }
    *resultat = (int)valeur;
    return 1;
}

static void statistiques(const int *valeurs, size_t taille, long long *somme, int *minimum, int *maximum)
{
    size_t i;
    *somme = 0;
    *minimum = valeurs[0];
    *maximum = valeurs[0];
    for (i = 0; i < taille; ++i) {
        *somme += valeurs[i];
        if (valeurs[i] < *minimum) *minimum = valeurs[i];
        if (valeurs[i] > *maximum) *maximum = valeurs[i];
    }
}

int main(int argc, char **argv)
{
    int *valeurs, minimum, maximum, i;
    long long somme;
    size_t taille;
    if (argc < 2 || argc > 1001) {
        fputs("usage: c_tableaux entier [entier ...], au plus 1000\n", stderr);
        return 2;
    }
    taille = (size_t)(argc - 1);
    valeurs = malloc(taille * sizeof *valeurs);
    if (valeurs == NULL) return 3;
    for (i = 1; i < argc; ++i) {
        if (!lire_entier(argv[i], &valeurs[i - 1])) {
            fputs("entier invalide ou hors limites\n", stderr);
            free(valeurs);
            return 2;
        }
    }
    statistiques(valeurs, taille, &somme, &minimum, &maximum);
    printf("somme=%lld min=%d max=%d\n", somme, minimum, maximum);
    free(valeurs);
    return 0;
}
