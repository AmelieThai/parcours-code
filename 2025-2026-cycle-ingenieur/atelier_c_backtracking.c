/* Décider une somme de sous-ensemble puis compter toutes les solutions par indices.
 * Arbre de choix exponentiel borné à 20 éléments, valeurs non négatives. Atelier pédagogique de calcul et algorithmique.
 * Exemple : ./atelier_c_backtracking compter 3 1 2 3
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
int existe(const int *v,int n,int cible) { if(cible==0) { return 1; } if(n==0 || cible<0) { return 0; } return existe(v+1,n-1,cible) || existe(v+1,n-1,cible-v[0]); }

unsigned long long compter(const int *v,int n,int cible) { if(cible<0) { return 0; } if(n==0) { return cible==0; } return compter(v+1,n-1,cible)+compter(v+1,n-1,cible-v[0]); }

int main(int argc,char **argv) {
    const char *mode;
    if(argc<2) { return erreur(); }
    mode=argv[1];
    if(strcmp(mode,"somme")!=0 && strcmp(mode,"compter")!=0) { return erreur(); }
    int cible,v[256],n,i;
    if(argc<3 || !lire(argv[2],0,1000000,&cible) || !charger(argc,argv,3,v,&n) || n>20) { return erreur(); }
    for(i=0;i<n;i++) { if(v[i]<0) { return erreur(); } }

    if(strcmp(mode,"somme")==0) {
        printf("existe=%d\n",existe(v,n,cible));
        return 0;
    }
    printf("solutions=%llu\n",compter(v,n,cible));
    return 0;
}
