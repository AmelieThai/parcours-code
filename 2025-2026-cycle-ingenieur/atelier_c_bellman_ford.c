/* Calculer des distances avec poids négatifs puis diagnostiquer les cycles négatifs accessibles.
 * Relaxations répétées, accessibilité et limite des chemins minimaux. Atelier pédagogique de calcul et algorithmique.
 * Exemple : ./atelier_c_bellman_ford cycle 2 0 0:1:1 1:0:-2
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
int bellman(int n,int e,const int *a,const int *b,const int *w,int source,long long *d) { int i,t,change; for(i=0;i<n;i++) { d[i]=INF; } d[source]=0; for(t=1;t<n;t++) { change=0; for(i=0;i<e;i++) { if(d[a[i]]!=INF && d[b[i]]>d[a[i]]+w[i]) { d[b[i]]=d[a[i]]+w[i]; change=1; } } if(!change) { break; } } for(i=0;i<e;i++) { if(d[a[i]]!=INF && d[b[i]]>d[a[i]]+w[i]) { return 1; } } return 0; }


int main(int argc,char **argv) {
    const char *mode;
    if(argc<2) { return erreur(); }
    mode=argv[1];
    if(strcmp(mode,"distances")!=0 && strcmp(mode,"cycle")!=0) { return erreur(); }
    int n,source,a[512],b[512],w[512],e,i,cycle; long long d[32];
    if(argc<4 || argc>516 || !lire(argv[2],1,32,&n) || !lire(argv[3],0,n-1,&source)) { return erreur(); }
    e=argc-4; for(i=0;i<e;i++) { if(!arete(argv[4+i],n,1,1,&a[i],&b[i],&w[i])) { return erreur(); } }
    cycle=bellman(n,e,a,b,w,source,d);

    if(strcmp(mode,"distances")==0) {
        if(cycle) { return erreur(); } affiche_ll(d,n);
        return 0;
    }
    printf("cycle=%d\n",cycle);
    return 0;
}
