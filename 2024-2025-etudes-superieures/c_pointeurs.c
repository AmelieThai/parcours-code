/* Révisions MPI en candidat libre pendant les études supérieures.
 * Consigne : échanger deux entiers par passage de leurs adresses.
 * Exemple : ./c_pointeurs 4 -2 -> a=-2 b=4
 * Les pointeurs passés à echanger doivent désigner deux entiers valides.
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

static void echanger(int *a, int *b)
{
    int temporaire = *a;
    *a = *b;
    *b = temporaire;
}

int main(int argc, char **argv)
{
    int a, b;
    if (argc != 3 || !lire_entier(argv[1], &a) || !lire_entier(argv[2], &b)) {
        fputs("usage: c_pointeurs a b, entiers entre -1000000 et 1000000\n", stderr);
        return 2;
    }
    echanger(&a, &b);
    printf("a=%d b=%d\n", a, b);
    return 0;
}
