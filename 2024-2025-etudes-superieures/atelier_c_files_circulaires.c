/* Enfiler des valeurs puis effectuer des rotations par défilement et réinsertion.
 * File FIFO, indices modulo et capacité bornée. Révisions MPI en candidat libre pendant les études supérieures.
 * Exemple : ./atelier_c_files_circulaires rotation 3 2 1 2 3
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
typedef struct { int v[128],tete,taille,capacite; } File;
int enfiler(File *f,int x) { if(f->taille==f->capacite) { return 0; } f->v[(f->tete+f->taille)%f->capacite]=x; f->taille++; return 1; }
int defiler(File *f,int *x) { if(!f->taille) { return 0; } *x=f->v[f->tete]; f->tete=(f->tete+1)%f->capacite; f->taille--; return 1; }
void afficher_file(const File *f) { int i; for(i=0;i<f->taille;i++) { if(i) { putchar(','); } printf("%d",f->v[(f->tete+i)%f->capacite]); } putchar('\n'); }


int main(int argc,char **argv) {
    const char *mode;
    if(argc<2) { return erreur(); }
    mode=argv[1];
    if(strcmp(mode,"file")!=0 && strcmp(mode,"rotation")!=0) { return erreur(); }
    File f={{0},0,0,0}; int v[256],n,i,debut=3,rotations=0;
    if(argc<3 || !lire(argv[2],1,128,&f.capacite)) { return erreur(); }
    if(strcmp(mode,"rotation")==0) { if(argc<4 || !lire(argv[3],0,10000,&rotations)) { return erreur(); } debut=4; }
    if(!charger(argc,argv,debut,v,&n) || n>f.capacite) { return erreur(); }
    for(i=0;i<n;i++) { if(!enfiler(&f,v[i])) { return erreur(); } }

    if(strcmp(mode,"file")==0) {
        afficher_file(&f);
        return 0;
    }
    for(i=0;i<rotations && f.taille;i++) { int x; if(!defiler(&f,&x) || !enfiler(&f,x)) { return erreur(); } } afficher_file(&f);
    return 0;
}
