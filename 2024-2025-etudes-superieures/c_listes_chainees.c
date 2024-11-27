/* Révisions MPI en candidat libre pendant les études supérieures.
 * Consigne : insérer en tête d'une liste chaînée, parcourir et libérer.
 * Exemple : ./c_listes_chainees 1 2 3 -> liste=3,2,1 taille=3
 * La liste vide est acceptée. Au plus 1000 entiers bornés à +/-1000000.
 */
#include <errno.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct Noeud {
    int valeur;
    struct Noeud *suivant;
} Noeud;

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

static int inserer_tete(Noeud **tete, int valeur)
{
    Noeud *nouveau = malloc(sizeof *nouveau);
    if (nouveau == NULL) return 0;
    nouveau->valeur = valeur;
    nouveau->suivant = *tete;
    *tete = nouveau;
    return 1;
}

static void liberer(Noeud *tete)
{
    while (tete != NULL) {
        Noeud *suivant = tete->suivant;
        free(tete);
        tete = suivant;
    }
}

int main(int argc, char **argv)
{
    Noeud *tete = NULL;
    const Noeud *courant;
    size_t taille = 0;
    int i, valeur;
    if (argc > 1001) {
        fputs("au plus 1000 valeurs\n", stderr);
        return 2;
    }
    for (i = 1; i < argc; ++i) {
        if (!lire_entier(argv[i], &valeur)) {
            fputs("entier invalide ou hors limites\n", stderr);
            liberer(tete);
            return 2;
        }
        if (!inserer_tete(&tete, valeur)) {
            liberer(tete);
            return 3;
        }
    }
    fputs("liste=", stdout);
    for (courant = tete; courant != NULL; courant = courant->suivant) {
        if (taille != 0) putchar(',');
        printf("%d", courant->valeur);
        ++taille;
    }
    printf(" taille=%zu\n", taille);
    liberer(tete);
    return 0;
}
