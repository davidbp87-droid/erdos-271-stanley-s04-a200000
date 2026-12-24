// Stanley S(0,4) forward marking, bitset forbidden array.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
static double now(struct timespec*t){clock_gettime(CLOCK_MONOTONIC,t);return t->tv_sec+t->tv_nsec/1e9;}
int main(int argc,char**argv){
  long K=atol(argv[1]); uint64_t cap=strtoull(argv[2],0,10); const char*out=argv[3];
  uint8_t* forb=calloc(cap/8+1,1);
  uint32_t* a=malloc((K+1)*sizeof(uint32_t));
  if(!forb||!a){fprintf(stderr,"alloc fail\n");return 1;}
  a[0]=0;a[1]=4; forb[8>>3]|=1<<(8&7);
  struct timespec ts; double t0=now(&ts);
  for(long j=2;j<=K;j++){
    uint64_t c=(uint64_t)a[j-1]+1;
    while(c<=cap && (forb[c>>3]>>(c&7)&1)) c++;
    if(c>cap){fprintf(stderr,"cap exceeded j=%ld\n",j);return 2;}
    a[j]=(uint32_t)c; uint64_t two=2*c;
    for(long i=j-1;i>=0;i--){
      uint64_t v=two-a[i];
      if(v>cap) break;
      forb[v>>3]|=(uint8_t)(1<<(v&7));
    }
    if(j%20000==0) fprintf(stderr,"j=%ld a=%u t=%.1fs\n",j,a[j],now(&ts)-t0);
  }
  fprintf(stderr,"done K=%ld a_K=%u t=%.2fs\n",K,a[K],now(&ts)-t0);
  FILE*f=fopen(out,"wb");fwrite(a,sizeof(uint32_t),K+1,f);fclose(f);
  printf("a_%ld=%u\n",K,a[K]); return 0;
}
