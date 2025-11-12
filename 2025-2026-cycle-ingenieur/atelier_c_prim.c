/* Calculer le coût minimal d’un arbre couvrant puis exposer ses parents.
 * Frontière gloutonne O(V²), graphe non orienté et connexité. Atelier pédagogique de calcul et algorithmique.
 * Exemple : ./atelier_c_prim parents 3 0:1:1 1:2:2 0:2:5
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
int prim(const long long *adj,int n,int *parent,long long *total) { long long cout[32]; int pris[32]={0},i,t; for(i=0;i<n;i++) { cout[i]=INF; parent[i]=-1; } cout[0]=0; *total=0; for(t=0;t<n;t++) { int u=-1; for(i=0;i<n;i++) { if(!pris[i] && (u<0 || cout[i]<cout[u])) { u=i; } } if(u<0 || cout[u]==INF) { return 0; } pris[u]=1; *total+=cout[u]; for(i=0;i<n;i++) { if(!pris[i] && adj[u*n+i]<cout[i]) { cout[i]=adj[u*n+i]; parent[i]=u; } } } return 1; }


int main(int argc,char **argv) {
    const char *mode;
    if(argc<2) { return erreur(); }
    mode=argv[1];
    if(strcmp(mode,"cout")!=0 && strcmp(mode,"parents")!=0) { return erreur(); }
    int n,i,a,b,w,parent[32]; long long adj[1024],total;
    if(argc<3 || argc>515 || !lire(argv[2],1,32,&n)) { return erreur(); }
    for(i=0;i<n*n;i++) { adj[i]=INF; }
    for(i=3;i<argc;i++) { if(!arete(argv[i],n,1,1,&a,&b,&w)) { return erreur(); } if(w<adj[a*n+b]) { adj[a*n+b]=adj[b*n+a]=w; } }
    if(!prim(adj,n,parent,&total)) { return erreur(); }

    if(strcmp(mode,"cout")==0) {
        printf("cout=%lld\n",total);
        return 0;
    }
    affiche_i(parent,n);
    return 0;
}
