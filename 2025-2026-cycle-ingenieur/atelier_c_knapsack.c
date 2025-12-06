/* Optimiser la valeur d’un sac borné puis reconstruire les objets retenus.
 * Programmation dynamique O(N*C), chaque objet utilisé au plus une fois. Atelier pédagogique de calcul et algorithmique.
 * Exemple : ./atelier_c_knapsack objets 5 2:3 3:4 4:5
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
int objet(const char *s,int *poids,int *valeur) { char *fin; const char *p; long a,b; errno=0; a=strtol(s,&fin,10); if(errno || fin==s || *fin!=':' || a<1 || a>128) { return 0; } p=fin+1; errno=0; b=strtol(p,&fin,10); if(errno || fin==p || *fin || b<0 || b>1000000) { return 0; } *poids=(int)a; *valeur=(int)b; return 1; }


int main(int argc,char **argv) {
    const char *mode;
    if(argc<2) { return erreur(); }
    mode=argv[1];
    if(strcmp(mode,"valeur")!=0 && strcmp(mode,"objets")!=0) { return erreur(); }
    int capacite,n,i,c,poids[64],valeur[64]; long long dp[65][129]={{0}};
    if(argc<3 || argc>67 || !lire(argv[2],0,128,&capacite)) { return erreur(); }
    n=argc-3; for(i=0;i<n;i++) { if(!objet(argv[3+i],&poids[i],&valeur[i])) { return erreur(); } }
    for(i=1;i<=n;i++) { for(c=0;c<=capacite;c++) { dp[i][c]=dp[i-1][c]; if(poids[i-1]<=c && dp[i-1][c-poids[i-1]]+valeur[i-1]>dp[i][c]) { dp[i][c]=dp[i-1][c-poids[i-1]]+valeur[i-1]; } } }

    if(strcmp(mode,"valeur")==0) {
        printf("valeur=%lld\n",dp[n][capacite]);
        return 0;
    }
    { int choisis[64],compte=0; c=capacite; for(i=n;i>0;i--) { if(dp[i][c]!=dp[i-1][c]) { choisis[compte++]=i-1; c-=poids[i-1]; } } for(i=compte-1;i>=0;i--) { if(i!=compte-1) { putchar(','); } printf("%d",choisis[i]); } putchar('\n'); }
    return 0;
}
