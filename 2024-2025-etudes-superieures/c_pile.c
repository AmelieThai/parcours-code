/* Révisions MPI en candidat libre pendant les études supérieures.
 * Consigne : réaliser une pile dynamique, avec croissance et dépilement.
 * Exemple : ./c_pile 1 2 pop -> depile=2, puis taille=1 sommet=1
 * Chaque entier empile ; le mot pop dépile. Dépiler à vide est une erreur.
 */
#include <errno.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    int *elements;
    size_t taille;
    size_t capacite;
} Pile;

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

static int empiler(Pile *pile, int valeur)
{
    if (pile->taille == pile->capacite) {
        size_t nouvelle = pile->capacite == 0 ? 4 : 2 * pile->capacite;
        int *elements = realloc(pile->elements, nouvelle * sizeof *elements);
        if (elements == NULL) return 0;
        pile->elements = elements;
        pile->capacite = nouvelle;
    }
    pile->elements[pile->taille++] = valeur;
    return 1;
}

static int depiler(Pile *pile, int *valeur)
{
    if (pile->taille == 0) return 0;
    *valeur = pile->elements[--pile->taille];
    return 1;
}

int main(int argc, char **argv)
{
    Pile pile = {NULL, 0, 0};
    int i, valeur;
    if (argc > 1001) {
        fputs("au plus 1000 operations\n", stderr);
        return 2;
    }
    for (i = 1; i < argc; ++i) {
        if (strcmp(argv[i], "pop") == 0) {
            if (!depiler(&pile, &valeur)) {
                fputs("pile vide\n", stderr);
                free(pile.elements);
                return 2;
            }
            printf("depile=%d\n", valeur);
        } else {
            if (!lire_entier(argv[i], &valeur)) {
                fputs("entier invalide ou hors limites\n", stderr);
                free(pile.elements);
                return 2;
            }
            if (!empiler(&pile, valeur)) {
                free(pile.elements);
                return 3;
            }
        }
    }
    if (pile.taille == 0) puts("taille=0 sommet=vide");
    else printf("taille=%zu sommet=%d\n", pile.taille, pile.elements[pile.taille - 1]);
    free(pile.elements);
    return 0;
}
