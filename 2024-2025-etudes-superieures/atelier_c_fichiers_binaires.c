/* Écrire des entiers signés 32 bits little-endian puis relire le format portable.
 * Entrées-sorties binaires, taille de bloc et libération des fichiers. Révisions MPI en candidat libre pendant les études supérieures.
 * Exemple : ./atelier_c_fichiers_binaires lire demo.bin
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
int ecrire_fichier(const char *chemin,const int *v,int n) { FILE *f=fopen(chemin,"wb"); int i; if(!f) { return 0; } for(i=0;i<n;i++) { uint32_t x=(uint32_t)(int32_t)v[i]; unsigned char b[4]; int j; for(j=0;j<4;j++) { b[j]=(unsigned char)(x>>(8*j)); } if(fwrite(b,1,4,f)!=4) { fclose(f); return 0; } } return fclose(f)==0; }

int lire_fichier(const char *chemin) { FILE *f=fopen(chemin,"rb"); unsigned char b[4]; size_t compte; long long valeurs[256]; int n=0; if(!f) { return 0; } while((compte=fread(b,1,4,f))!=0) { uint32_t x; if(compte!=4 || n==256) { fclose(f); return 0; } x=(uint32_t)b[0]|((uint32_t)b[1]<<8)|((uint32_t)b[2]<<16)|((uint32_t)b[3]<<24); valeurs[n++]=x<=INT32_MAX?(long long)x:(long long)x-4294967296LL; } if(ferror(f)) { fclose(f); return 0; } if(fclose(f)!=0) { return 0; } affiche_ll(valeurs,n); return 1; }

int main(int argc,char **argv) {
    const char *mode;
    if(argc<2) { return erreur(); }
    mode=argv[1];
    if(strcmp(mode,"ecrire")!=0 && strcmp(mode,"lire")!=0) { return erreur(); }
    if(argc<3) { return erreur(); }

    if(strcmp(mode,"ecrire")==0) {
        int v[256],n; if(!charger(argc,argv,3,v,&n) || !ecrire_fichier(argv[2],v,n)) { return erreur(); } printf("ecrits=%d\n",n);
        return 0;
    }
    if(argc!=3 || !lire_fichier(argv[2])) { return erreur(); }
    return 0;
}
