/* Maintenir le minimum dans un tas puis extraire tous les éléments en ordre.
 * Tas binaire, remontée, descente et tri en O(n log n). Révisions MPI en candidat libre pendant les études supérieures.
 * Exemple : ./atelier_c_heap trier 4 -2 4 3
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
void pousser(int *h,int *n,int x) { int i=(*n)++; while(i>0 && h[(i-1)/2]>x) { h[i]=h[(i-1)/2]; i=(i-1)/2; } h[i]=x; }
int extraire(int *h,int *n) { int resultat=h[0],x=h[--*n],i=0; while(2*i+1<*n) { int j=2*i+1; if(j+1<*n && h[j+1]<h[j]) { j++; } if(h[j]>=x) { break; } h[i]=h[j]; i=j; } if(*n) { h[i]=x; } return resultat; }


int main(int argc,char **argv) {
    const char *mode;
    if(argc<2) { return erreur(); }
    mode=argv[1];
    if(strcmp(mode,"minimum")!=0 && strcmp(mode,"trier")!=0) { return erreur(); }
    int v[256],h[256],n,i,taille=0;
    if(!charger(argc,argv,2,v,&n)) { return erreur(); }
    for(i=0;i<n;i++) { pousser(h,&taille,v[i]); }

    if(strcmp(mode,"minimum")==0) {
        if(!taille) { return erreur(); } printf("minimum=%d\n",h[0]);
        return 0;
    }
    for(i=0;i<n;i++) { v[i]=extraire(h,&taille); } affiche_i(v,n);
    return 0;
}
