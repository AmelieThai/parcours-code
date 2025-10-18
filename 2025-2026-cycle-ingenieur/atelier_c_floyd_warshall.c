/* Calculer les distances toutes paires puis le diamètre orienté d’un réseau fortement connexe.
 * Programmation dynamique O(V³), infini et détection des cycles négatifs. Atelier pédagogique de calcul et algorithmique.
 * Exemple : ./atelier_c_floyd_warshall diametre 2 0:1:2 1:0:3
 */

#include <errno.h>
#include <limits.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define INF (LLONG_MAX/4)
int lire(const char *s, long bas, long haut, int *v) {
    char *fin; long x; errno=0; x=strtol(s,&fin,10);
    if(errno || fin==s || *fin || x<bas || x>haut) { return 0; }
    *v=(int)x; return 1;
}
int erreur(void) { fputs("arguments invalides ou limite depassee\n",stderr); return 2; }
int charger(int argc,char **argv,int debut,int *v,int *n) {
    int i; *n=argc-debut; if(*n<0 || *n>256) { return 0; }
    for(i=0;i<*n;i++) { if(!lire(argv[debut+i],-1000000,1000000,&v[i])) { return 0; } }
    return 1;
}
void affiche_i(const int *v,int n) {
    int i; for(i=0;i<n;i++) { if(i) { putchar(','); } printf("%d",v[i]); } putchar('\n');
}
void affiche_ll(const long long *v,int n) {
    int i; for(i=0;i<n;i++) { if(i) { putchar(','); } if(v[i]==INF) { fputs("inf",stdout); } else { printf("%lld",v[i]); } } putchar('\n');
}
int arete(const char *s,int n,int pond,int negatif,int *a,int *b,int *w) {
    int i,limite=pond?3:2; long v[3]={0,0,1}; const char *p=s; char *fin;
    for(i=0;i<limite;i++) {
        errno=0; v[i]=strtol(p,&fin,10);
        if(errno || fin==p || v[i]<(i==2 && negatif?-1000000:0) || v[i]>(i==2?1000000:n-1)) { return 0; }
        if(i+1<limite) { if(*fin!=':') { return 0; } p=fin+1; } else { if(*fin) { return 0; } }
    }
    *a=(int)v[0]; *b=(int)v[1]; *w=(int)v[2]; return 1;
}
int floyd(long long *d,int n) {
    int i,j,k;
    for(k=0;k<n;k++) {
        for(i=0;i<n;i++) { for(j=0;j<n;j++) {
            if(d[i*n+k]!=INF && d[k*n+j]!=INF) {
                /* Chaque distance reste dans [-INF, INF] : la somme
                 * intermediaire tient dans long long. Saturer uniquement
                 * les valeurs hors de l'echelle des chemins simples. */
                long long candidat=d[i*n+k]+d[k*n+j];
                if(candidat < -INF) { candidat=-INF; }
                if(candidat < d[i*n+j]) { d[i*n+j]=candidat; }
            }
        } }
        /* Un cycle negatif rend les distances minimales indefinies. */
        for(i=0;i<n;i++) { if(d[i*n+i]<0) { return 0; } }
    }
    return 1;
}


int main(int argc,char **argv) {
    const char *mode;
    if(argc<2) { return erreur(); }
    mode=argv[1];
    if(strcmp(mode,"distances")!=0 && strcmp(mode,"diametre")!=0) { return erreur(); }
    int n,i,a,b,w; long long d[1024];
    if(argc<3 || argc>515 || !lire(argv[2],1,32,&n)) { return erreur(); }
    for(i=0;i<n*n;i++) { d[i]=i/n==i%n?0:INF; }
    for(i=3;i<argc;i++) { if(!arete(argv[i],n,1,1,&a,&b,&w)) { return erreur(); } if(w<d[a*n+b]) { d[a*n+b]=w; } }
    if(!floyd(d,n)) { return erreur(); }

    if(strcmp(mode,"distances")==0) {
        for(i=0;i<n;i++) { affiche_ll(d+i*n,n); }
        return 0;
    }
    { long long maximum=0; for(i=0;i<n*n;i++) { if(d[i]==INF) { return erreur(); } if(d[i]>maximum) { maximum=d[i]; } } printf("diametre=%lld\n",maximum); }
    return 0;
}
