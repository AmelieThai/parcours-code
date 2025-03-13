/* Ordonner un graphe acyclique puis calculer les niveaux de ses sommets.
 * Algorithme de Kahn et profondeur des dépendances. Révisions MPI en candidat libre pendant les études supérieures.
 * Exemple : ./atelier_c_tri_topologique niveaux 4 0:1 0:2 1:3 2:3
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
int topologique(const int *adj,int n,int *ordre) { int deg[32]={0},pris[32]={0},i,j,t; for(i=0;i<n;i++) { for(j=0;j<n;j++) { deg[j]+=adj[i*n+j]; } } for(t=0;t<n;t++) { int u=-1; for(i=0;i<n;i++) { if(!pris[i] && deg[i]==0) { u=i; break; } } if(u<0) { return 0; } ordre[t]=u; pris[u]=1; for(j=0;j<n;j++) { if(adj[u*n+j]) { deg[j]--; } } } return 1; }


int main(int argc,char **argv) {
    const char *mode;
    if(argc<2) { return erreur(); }
    mode=argv[1];
    if(strcmp(mode,"ordre")!=0 && strcmp(mode,"niveaux")!=0) { return erreur(); }
    int n,adj[1024]={0},ordre[32],i,a,b,w;
    if(argc<3 || argc>515 || !lire(argv[2],1,32,&n)) { return erreur(); }
    for(i=3;i<argc;i++) { if(!arete(argv[i],n,0,0,&a,&b,&w)) { return erreur(); } adj[a*n+b]=1; }
    if(!topologique(adj,n,ordre)) { return erreur(); }

    if(strcmp(mode,"ordre")==0) {
        affiche_i(ordre,n);
        return 0;
    }
    { int niveau[32]={0},t,j; for(t=0;t<n;t++) { int u=ordre[t]; for(j=0;j<n;j++) { if(adj[u*n+j] && niveau[j]<niveau[u]+1) { niveau[j]=niveau[u]+1; } } } affiche_i(niveau,n); }
    return 0;
}
