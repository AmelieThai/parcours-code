/* Chercher la première occurrence puis compter les occurrences chevauchantes.
 * Parcours de chaînes bornées et convention du motif vide. Révisions MPI en candidat libre pendant les études supérieures.
 * Exemple : ./atelier_c_recherche_motif compter aaaa aa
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


int main(int argc,char **argv) {
    const char *mode;
    if(argc<2) { return erreur(); }
    mode=argv[1];
    if(strcmp(mode,"chercher")!=0 && strcmp(mode,"compter")!=0) { return erreur(); }
    const char *texte,*motif; size_t n,m;
    if(argc!=4) { return erreur(); } texte=argv[2]; motif=argv[3]; n=strlen(texte); m=strlen(motif);
    if(n>4096 || m>4096) { return erreur(); }

    if(strcmp(mode,"chercher")==0) {
        const char *p=strstr(texte,motif); printf("indice=%ld\n",p?(long)(p-texte):-1L);
        return 0;
    }
    { size_t i,total=0; for(i=0;i<=n;i++) { if(m<=n-i && strncmp(texte+i,motif,m)==0) { total++; } } printf("occurrences=%zu\n",total); }
    return 0;
}
