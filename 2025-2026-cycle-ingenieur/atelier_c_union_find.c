/* Fusionner des ensembles disjoints puis afficher les représentants comprimés.
 * Union par taille, compression de chemin et partition de sommets. Atelier pédagogique de calcul et algorithmique.
 * Exemple : ./atelier_c_union_find representants 4 0:1 2:3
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
int racine(int *p,int x) { while(p[x]!=x) { p[x]=p[p[x]]; x=p[x]; } return x; }
int fusion(int *p,int *taille,int a,int b) { int t; a=racine(p,a); b=racine(p,b); if(a==b) { return 0; } if(taille[a]<taille[b]) { t=a;a=b;b=t; } p[b]=a; taille[a]+=taille[b]; return 1; }


int main(int argc,char **argv) {
    const char *mode;
    if(argc<2) { return erreur(); }
    mode=argv[1];
    if(strcmp(mode,"composantes")!=0 && strcmp(mode,"representants")!=0) { return erreur(); }
    int n,p[32],taille[32],i,a,b,w,total;
    if(argc<3 || argc>515 || !lire(argv[2],1,32,&n)) { return erreur(); } total=n;
    for(i=0;i<n;i++) { p[i]=i; taille[i]=1; }
    for(i=3;i<argc;i++) { if(!arete(argv[i],n,0,0,&a,&b,&w)) { return erreur(); } total-=fusion(p,taille,a,b); }

    if(strcmp(mode,"composantes")==0) {
        printf("composantes=%d\n",total);
        return 0;
    }
    for(i=0;i<n;i++) { p[i]=racine(p,i); } affiche_i(p,n);
    return 0;
}
