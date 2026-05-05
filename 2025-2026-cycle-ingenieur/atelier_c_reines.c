/* Compter les placements de reines puis produire un premier placement valide.
 * Retour arrière et occupation des colonnes/diagonales, n au plus 12. Atelier pédagogique de calcul et algorithmique.
 * Exemple : ./atelier_c_reines solution 4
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
unsigned long long compter_reines(int n,int ligne,unsigned int colonnes,unsigned int dg,unsigned int dd) { unsigned long long total=0; unsigned int masque=(1U<<n)-1U,libres=masque&~(colonnes|dg|dd); if(ligne==n) { return 1; } while(libres) { unsigned int bit=libres&(~libres+1U); libres-=bit; total+=compter_reines(n,ligne+1,colonnes|bit,((dg|bit)<<1)&masque,(dd|bit)>>1); } return total; }

int premiere(int n,int ligne,unsigned int c,unsigned int dg,unsigned int dd,int *choix) { unsigned int masque=(1U<<n)-1U,libres=masque&~(c|dg|dd); if(ligne==n) { return 1; } while(libres) { unsigned int bit=libres&(~libres+1U),copie=bit; int colonne=0; libres-=bit; while(copie>1U) { copie>>=1; colonne++; } choix[ligne]=colonne; if(premiere(n,ligne+1,c|bit,((dg|bit)<<1)&masque,(dd|bit)>>1,choix)) { return 1; } } return 0; }

int main(int argc,char **argv) {
    const char *mode;
    if(argc<2) { return erreur(); }
    mode=argv[1];
    if(strcmp(mode,"compter")!=0 && strcmp(mode,"solution")!=0) { return erreur(); }
    int n;
    if(argc!=3 || !lire(argv[2],1,12,&n)) { return erreur(); }

    if(strcmp(mode,"compter")==0) {
        printf("solutions=%llu\n",compter_reines(n,0,0,0,0));
        return 0;
    }
    { int colonnes[12]; if(premiere(n,0,0,0,0,colonnes)) { affiche_i(colonnes,n); } else { puts("aucune"); } }
    return 0;
}
