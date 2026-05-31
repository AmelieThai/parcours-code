/* Calculer le coût pondéré minimal puis les longueurs des codes de chaque symbole.
 * Fusion gloutonne, arbre de préfixes ; un symbole unique reçoit une longueur nulle. Atelier pédagogique de calcul et algorithmique.
 * Exemple : ./atelier_c_huffman longueurs 5 9 12 13 16 45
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
long long construire(int *frequences,int n,int *parents) { long long poids[64],total=0; int actifs[64]={0},i,taille=n; for(i=0;i<64;i++) { parents[i]=-1; } for(i=0;i<n;i++) { poids[i]=frequences[i]; actifs[i]=1; } while(taille<2*n-1) { int a=-1,b=-1; for(i=0;i<taille;i++) { if(actifs[i] && (a<0 || poids[i]<poids[a])) { a=i; } } actifs[a]=0; for(i=0;i<taille;i++) { if(actifs[i] && (b<0 || poids[i]<poids[b])) { b=i; } } actifs[b]=0; poids[taille]=poids[a]+poids[b]; total+=poids[taille]; parents[a]=parents[b]=taille; actifs[taille++]=1; } return total; }


int main(int argc,char **argv) {
    const char *mode;
    if(argc<2) { return erreur(); }
    mode=argv[1];
    if(strcmp(mode,"cout")!=0 && strcmp(mode,"longueurs")!=0) { return erreur(); }
    int frequences[256],n,i,parents[64]; long long cout;
    if(!charger(argc,argv,2,frequences,&n) || n<1 || n>32) { return erreur(); }
    for(i=0;i<n;i++) { if(frequences[i]<=0) { return erreur(); } }
    cout=construire(frequences,n,parents);

    if(strcmp(mode,"cout")==0) {
        printf("cout=%lld\n",cout);
        return 0;
    }
    { int longueurs[32]; for(i=0;i<n;i++) { int j=i; longueurs[i]=0; while(parents[j]>=0) { longueurs[i]++; j=parents[j]; } } affiche_i(longueurs,n); }
    return 0;
}
