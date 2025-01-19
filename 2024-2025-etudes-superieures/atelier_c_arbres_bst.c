/* Insérer et rechercher dans un arbre binaire puis afficher son parcours infixe.
 * Arbre binaire dynamique sans équilibrage, libération récursive. Révisions MPI en candidat libre pendant les études supérieures.
 * Exemple : ./atelier_c_arbres_bst parcours 3 1 2 2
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
typedef struct Noeud { int x; struct Noeud *g,*d; } Noeud;
int inserer(Noeud **r,int x) { while(*r) { if(x==(*r)->x) { return 1; } r=x<(*r)->x?&(*r)->g:&(*r)->d; } *r=calloc(1,sizeof **r); if(!*r) { return 0; } (*r)->x=x; return 1; }
int contient(const Noeud *r,int x) { while(r && r->x!=x) { r=x<r->x?r->g:r->d; } return r!=NULL; }
void liberer_arbre(Noeud *r) { if(r) { liberer_arbre(r->g); liberer_arbre(r->d); free(r); } }

void parcours(const Noeud *r,int *premier) { if(r) { parcours(r->g,premier); if(!*premier) { putchar(','); } printf("%d",r->x); *premier=0; parcours(r->d,premier); } }

int main(int argc,char **argv) {
    const char *mode;
    if(argc<2) { return erreur(); }
    mode=argv[1];
    if(strcmp(mode,"chercher")!=0 && strcmp(mode,"parcours")!=0) { return erreur(); }
    Noeud *racine=NULL; int v[256],n,i,cible=0,debut=2;
    if(strcmp(mode,"chercher")==0) { if(argc<3 || !lire(argv[2],-1000000,1000000,&cible)) { return erreur(); } debut=3; }
    if(!charger(argc,argv,debut,v,&n)) { return erreur(); }
    for(i=0;i<n;i++) { if(!inserer(&racine,v[i])) { liberer_arbre(racine); return 3; } }

    if(strcmp(mode,"chercher")==0) {
        printf("present=%d\n",contient(racine,cible)); liberer_arbre(racine);
        return 0;
    }
    { int premier=1; parcours(racine,&premier); putchar('\n'); liberer_arbre(racine); }
    return 0;
}
