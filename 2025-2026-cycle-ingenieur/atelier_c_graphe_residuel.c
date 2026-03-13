/* Construire un réseau de capacités puis augmenter le flot sur un arc.
 * Capacité inverse et primitive d’augmentation ; pas un solveur de flot complet. Atelier pédagogique de calcul et algorithmique.
 * Exemple : ./atelier_c_graphe_residuel augmenter 2 0 1 3 0:1:5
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


int main(int argc,char **argv) {
    const char *mode;
    if(argc<2) { return erreur(); }
    mode=argv[1];
    if(strcmp(mode,"reseau")!=0 && strcmp(mode,"augmenter")!=0) { return erreur(); }
    int n,i,u=0,v=0,delta=0,debut=3,a,b,w; long long capacites[1024]={0};
    if(argc<3 || !lire(argv[2],1,32,&n)) { return erreur(); }
    if(strcmp(mode,"augmenter")==0) { if(argc<6 || !lire(argv[3],0,n-1,&u) || !lire(argv[4],0,n-1,&v) || u==v || !lire(argv[5],0,1000000,&delta)) { return erreur(); } debut=6; }
    if(argc-debut>512) { return erreur(); }
    for(i=debut;i<argc;i++) { if(!arete(argv[i],n,1,0,&a,&b,&w)) { return erreur(); } capacites[a*n+b]+=w; }

    if(strcmp(mode,"reseau")==0) {
        for(i=0;i<n;i++) { affiche_ll(capacites+i*n,n); }
        return 0;
    }
    if(capacites[u*n+v]<delta) { return erreur(); } capacites[u*n+v]-=delta; capacites[v*n+u]+=delta; for(i=0;i<n;i++) { affiche_ll(capacites+i*n,n); }
    return 0;
}
