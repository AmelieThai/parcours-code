/* Révisions MPI en candidat libre pendant les études supérieures.
 * Consigne : calculer les distances en nombre d'arêtes par parcours BFS.
 * Exemple : ./c_parcours_graphe 4 0 0:1 1:2 -> distances=0,1,2,-1
 * Graphe non orienté, 1 à 64 sommets, au plus 1024 arêtes.
 * -1 désigne un sommet inaccessible. Matrice d'adjacence : coût O(V^2).
 */
#include <errno.h>
#include <stdio.h>
#include <stdlib.h>

#define MAX_SOMMETS 64

static int lire_borne(const char *texte, long minimum, long maximum, int *resultat)
{
    char *fin;
    long valeur;
    errno = 0;
    valeur = strtol(texte, &fin, 10);
    if (errno != 0 || fin == texte || *fin != '\0' || valeur < minimum || valeur > maximum) return 0;
    *resultat = (int)valeur;
    return 1;
}

static int lire_arete(const char *texte, int n, int *a, int *b)
{
    char *fin;
    const char *debut;
    long premier, second;
    errno = 0;
    premier = strtol(texte, &fin, 10);
    if (errno != 0 || fin == texte || *fin != ':' || premier < 0 || premier >= n) return 0;
    debut = fin + 1;
    errno = 0;
    second = strtol(debut, &fin, 10);
    if (errno != 0 || fin == debut || *fin != '\0' || second < 0 || second >= n) return 0;
    *a = (int)premier;
    *b = (int)second;
    return 1;
}

static void bfs(const unsigned char *adjacence, int n, int source, int *distances)
{
    int file[MAX_SOMMETS], tete = 0, fin = 0, i;
    for (i = 0; i < n; ++i) distances[i] = -1;
    distances[source] = 0;
    file[fin++] = source;
    while (tete < fin) {
        int sommet = file[tete++];
        for (i = 0; i < n; ++i) {
            if (adjacence[(size_t)sommet * (size_t)n + (size_t)i] && distances[i] == -1) {
                distances[i] = distances[sommet] + 1;
                file[fin++] = i;
            }
        }
    }
}

int main(int argc, char **argv)
{
    int n, source, a, b, i, distances[MAX_SOMMETS];
    unsigned char *adjacence;
    if (argc < 3 || argc > 1027 || !lire_borne(argv[1], 1, MAX_SOMMETS, &n) || !lire_borne(argv[2], 0, n - 1, &source)) {
        fputs("usage: c_parcours_graphe n source [u:v ...], n entre 1 et 64\n", stderr);
        return 2;
    }
    adjacence = calloc((size_t)n * (size_t)n, sizeof *adjacence);
    if (adjacence == NULL) return 3;
    for (i = 3; i < argc; ++i) {
        if (!lire_arete(argv[i], n, &a, &b)) {
            fputs("arete invalide ou sommet hors limites\n", stderr);
            free(adjacence);
            return 2;
        }
        adjacence[(size_t)a * (size_t)n + (size_t)b] = 1;
        adjacence[(size_t)b * (size_t)n + (size_t)a] = 1;
    }
    bfs(adjacence, n, source, distances);
    fputs("distances=", stdout);
    for (i = 0; i < n; ++i) {
        if (i != 0) putchar(',');
        printf("%d", distances[i]);
    }
    putchar('\n');
    free(adjacence);
    return 0;
}
