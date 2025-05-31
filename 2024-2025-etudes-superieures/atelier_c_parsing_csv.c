/* Compter les champs d’une ligne CSV puis mesurer leurs longueurs décodées.
 * Automate de parsing, guillemets doubles échappés et champs vides. Révisions MPI en candidat libre pendant les études supérieures.
 * Exemple : ./atelier_c_parsing_csv longueurs "a""b",x,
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
int parser_csv(const char *p,int *longueurs,int *n) { *n=0; if(strlen(p)>4096) { return 0; } while(1) { int longueur=0; if(*n==128) { return 0; } if(*p=='"') { int ferme=0; p++; while(*p) { if(*p=='"') { if(p[1]=='"') { longueur++; p+=2; } else { p++; ferme=1; break; } } else { longueur++; p++; } } if(!ferme || (*p && *p!=',')) { return 0; } } else { while(*p && *p!=',') { if(*p=='"' || *p=='\n' || *p=='\r') { return 0; } longueur++; p++; } } longueurs[(*n)++]=longueur; if(!*p) { break; } p++; } return 1; }


int main(int argc,char **argv) {
    const char *mode;
    if(argc<2) { return erreur(); }
    mode=argv[1];
    if(strcmp(mode,"compter")!=0 && strcmp(mode,"longueurs")!=0) { return erreur(); }
    int longueurs[128],n;
    if(argc!=3 || !parser_csv(argv[2],longueurs,&n)) { return erreur(); }

    if(strcmp(mode,"compter")==0) {
        printf("champs=%d\n",n);
        return 0;
    }
    affiche_i(longueurs,n);
    return 0;
}
