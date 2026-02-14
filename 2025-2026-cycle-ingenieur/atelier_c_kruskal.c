/* Calculer le coût d’un arbre couvrant puis lister ses arêtes retenues.
 * Tri d’arêtes O(E log E), union-find et gestion des doublons. Atelier pédagogique de calcul et algorithmique.
 * Exemple : ./atelier_c_kruskal aretes 3 0:1:1 1:2:2 0:2:8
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
typedef struct { int a,b,w; } Arete;
int comparer(const void *x,const void *y) { const Arete *a=x,*b=y; if(a->w!=b->w) { return a->w<b->w?-1:1; } if(a->a!=b->a) { return a->a<b->a?-1:1; } return (a->b>b->b)-(a->b<b->b); }
int racine(int *p,int x) { while(p[x]!=x) { p[x]=p[p[x]]; x=p[x]; } return x; }


int main(int argc,char **argv) {
    const char *mode;
    if(argc<2) { return erreur(); }
    mode=argv[1];
    if(strcmp(mode,"cout")!=0 && strcmp(mode,"aretes")!=0) { return erreur(); }
    int n,e,i,parents[32],compte=0; Arete edges[512],retenues[31]; long long total=0;
    if(argc<3 || argc>515 || !lire(argv[2],1,32,&n)) { return erreur(); } e=argc-3;
    for(i=0;i<n;i++) { parents[i]=i; }
    for(i=0;i<e;i++) { if(!arete(argv[3+i],n,1,1,&edges[i].a,&edges[i].b,&edges[i].w)) { return erreur(); } }
    qsort(edges,(size_t)e,sizeof *edges,comparer);
    for(i=0;i<e && compte<n-1;i++) { int a=racine(parents,edges[i].a),b=racine(parents,edges[i].b); if(a!=b) { parents[b]=a; retenues[compte++]=edges[i]; total+=edges[i].w; } }
    if(compte!=n-1) { return erreur(); }

    if(strcmp(mode,"cout")==0) {
        printf("cout=%lld\n",total);
        return 0;
    }
    for(i=0;i<compte;i++) { if(i) { putchar(','); } printf("%d:%d:%d",retenues[i].a,retenues[i].b,retenues[i].w); } putchar('\n');
    return 0;
}
