/* Révisions MPI en candidat libre pendant les études supérieures.
 * Consigne : chercher les plus courtes distances d'un graphe pondéré orienté.
 * Exemple : ./c_dijkstra 4 0 0:1:9 0:2:1 2:1:2 -> distances=0,3,1,inf
 * 1 à 64 sommets ; poids entiers entre 0 et 1000000 ; O(V^2).
 * Les poids négatifs sont refusés. Les doublons gardent le poids minimal.
 */
#include <errno.h>
#include <limits.h>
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

static int lire_arete(const char *texte, int n, int *a, int *b, int *poids)
{
    long valeurs[3];
    int i;
    const char *debut = texte;
    char *fin;
    for (i = 0; i < 3; ++i) {
        errno = 0;
        valeurs[i] = strtol(debut, &fin, 10);
        if (errno != 0 || fin == debut || valeurs[i] < 0 || valeurs[i] > (i == 2 ? 1000000L : (long)n - 1)) return 0;
        if (i < 2) {
            if (*fin != ':') return 0;
            debut = fin + 1;
        } else if (*fin != '\0') return 0;
    }
    *a = (int)valeurs[0];
    *b = (int)valeurs[1];
    *poids = (int)valeurs[2];
    return 1;
}

static void dijkstra(const long long *adjacence, int n, int source, long long *distances)
{
    unsigned char visites[MAX_SOMMETS] = {0};
    int i, tour;
    for (i = 0; i < n; ++i) distances[i] = LLONG_MAX;
    distances[source] = 0;
    for (tour = 0; tour < n; ++tour) {
        int meilleur = -1;
        for (i = 0; i < n; ++i) {
            if (!visites[i] && (meilleur == -1 || distances[i] < distances[meilleur])) meilleur = i;
        }
        if (meilleur == -1 || distances[meilleur] == LLONG_MAX) break;
        visites[meilleur] = 1;
        for (i = 0; i < n; ++i) {
            long long poids = adjacence[(size_t)meilleur * (size_t)n + (size_t)i];
            if (poids >= 0 && distances[meilleur] <= LLONG_MAX - poids) {
                long long candidat = distances[meilleur] + poids;
                if (candidat < distances[i]) distances[i] = candidat;
            }
        }
    }
}

int main(int argc, char **argv)
{
    int n, source, a, b, poids, i;
    size_t case_indice, nombre_cases;
    long long *adjacence, distances[MAX_SOMMETS];
    if (argc < 3 || argc > 1027 || !lire_borne(argv[1], 1, MAX_SOMMETS, &n) || !lire_borne(argv[2], 0, n - 1, &source)) {
        fputs("usage: c_dijkstra n source [u:v:poids ...], n entre 1 et 64\n", stderr);
        return 2;
    }
    nombre_cases = (size_t)n * (size_t)n;
    adjacence = malloc(nombre_cases * sizeof *adjacence);
    if (adjacence == NULL) return 3;
    for (case_indice = 0; case_indice < nombre_cases; ++case_indice) adjacence[case_indice] = -1;
    for (i = 0; i < n; ++i) adjacence[(size_t)i * (size_t)n + (size_t)i] = 0;
    for (i = 3; i < argc; ++i) {
        if (!lire_arete(argv[i], n, &a, &b, &poids)) {
            fputs("arete invalide, poids negatif ou borne depassee\n", stderr);
            free(adjacence);
            return 2;
        }
        case_indice = (size_t)a * (size_t)n + (size_t)b;
        if (adjacence[case_indice] == -1 || poids < adjacence[case_indice]) adjacence[case_indice] = poids;
    }
    dijkstra(adjacence, n, source, distances);
    fputs("distances=", stdout);
    for (i = 0; i < n; ++i) {
        if (i != 0) putchar(',');
        if (distances[i] == LLONG_MAX) fputs("inf", stdout);
        else printf("%lld", distances[i]);
    }
    putchar('\n');
    free(adjacence);
    return 0;
}
