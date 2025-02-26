/* Révisions MPI en candidat libre pendant les études supérieures.
 * Consigne : stocker un ensemble d'entiers par adressage ouvert.
 * Exemple : ./c_table_hachage 2054 1 2054 1 -> present=1 distincts=2
 * La première valeur est la requête ; les suivantes forment l'ensemble.
 * Sondage linéaire, capacité fixe 2053 pour au plus 1000 clés.
 */
#include <errno.h>
#include <stdio.h>
#include <stdlib.h>

#define CAPACITE 2053U

typedef struct {
    int cles[CAPACITE];
    unsigned char occupe[CAPACITE];
    size_t taille;
} Table;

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

static size_t emplacement(const Table *table, int cle)
{
    size_t indice = (unsigned int)cle % CAPACITE;
    while (table->occupe[indice] && table->cles[indice] != cle) {
        indice = (indice + 1) % CAPACITE;
    }
    return indice;
}

static void inserer(Table *table, int cle)
{
    size_t indice = emplacement(table, cle);
    if (!table->occupe[indice]) {
        table->occupe[indice] = 1;
        table->cles[indice] = cle;
        ++table->taille;
    }
}

int main(int argc, char **argv)
{
    Table *table;
    int cible, cle, i;
    size_t indice;
    if (argc < 2 || argc > 1002 || !lire_entier(argv[1], &cible)) {
        fputs("usage: c_table_hachage requete [cles ...], entiers bornes\n", stderr);
        return 2;
    }
    table = calloc(1, sizeof *table);
    if (table == NULL) return 3;
    for (i = 2; i < argc; ++i) {
        if (!lire_entier(argv[i], &cle)) {
            fputs("cle invalide ou hors limites\n", stderr);
            free(table);
            return 2;
        }
        inserer(table, cle);
    }
    indice = emplacement(table, cible);
    printf("present=%d distincts=%zu\n", table->occupe[indice] != 0, table->taille);
    free(table);
    return 0;
}
