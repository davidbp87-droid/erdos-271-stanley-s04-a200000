// Independent certificate check for a claimed S(0,4) prefix a_0..a_K (uint32 LE file).
// Rebuilds ALL pair endpoints v=2y-x (x<y in the set) with v<=a_K into a bitset, then checks:
//  (i) a_0=0,a_1=4, strictly increasing;
//  (ii) no a_j (j>=1) is a pair endpoint  => 3-AP-free;
//  (iii) every integer c in [5,a_K] not in the set IS a pair endpoint => greedy completeness.
// (ii)+(iii) together certify the file is exactly the greedy Stanley prefix.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
static double now(struct timespec*t){clock_gettime(CLOCK_MONOTONIC,t);return t->tv_sec+t->tv_nsec/1e9;}
int main(int argc,char**argv){
  const char*path=argv[1];
  FILE*f=fopen(path,"rb"); if(!f){perror("open");return 1;}
  fseek(f,0,SEEK_END); long bytes=ftell(f); fseek(f,0,SEEK_SET);
  long n=bytes/4; uint32_t*a=malloc(bytes);
  if(fread(a,4,n,f)!=(size_t)n){fprintf(stderr,"read fail\n");return 1;}
  fclose(f);
  if(n<2||a[0]!=0||a[1]!=4){fprintf(stderr,"FAIL seed\n");return 1;}
  for(long j=1;j<n;j++) if(a[j]<=a[j-1]){fprintf(stderr,"FAIL increasing at %ld\n",j);return 1;}
  uint64_t cap=a[n-1];
  uint8_t* mark=calloc(cap/8+1,1);
  if(!mark){fprintf(stderr,"alloc fail\n");return 1;}
  struct timespec ts; double t0=now(&ts);
  uint64_t pairs=0;
  for(long j=1;j<n;j++){
    uint64_t two=2ULL*a[j];
    for(long i=j-1;i>=0;i--){
      uint64_t v=two-a[i];
      if(v>cap) break;
      mark[v>>3]|=(uint8_t)(1<<(v&7)); pairs++;
    }
    if(j%50000==0) fprintf(stderr,"rebuild j=%ld t=%.1fs\n",j,now(&ts)-t0);
  }
  fprintf(stderr,"pair endpoints marked: %llu, rebuild t=%.2fs\n",(unsigned long long)pairs,now(&ts)-t0);
  for(long j=1;j<n;j++)
    if(mark[a[j]>>3]>>(a[j]&7)&1){fprintf(stderr,"FAIL a_%ld=%u is covered (3-AP)\n",j,a[j]);return 1;}
  long p=2; // pointer into a, a[2]=5 expected region
  for(uint64_t c=5;c<=cap;c++){
    while(p<n && a[p]<c) p++;
    int in_set = (p<n && a[p]==c);
    int covered = (mark[c>>3]>>(c&7))&1;
    if(in_set && covered){fprintf(stderr,"FAIL c=%llu in set but covered\n",(unsigned long long)c);return 1;}
    if(!in_set && !covered){fprintf(stderr,"FAIL c=%llu omitted but not covered (greedy would take it)\n",(unsigned long long)c);return 1;}
  }
  printf("CERTIFICATE PASS n=%ld a_K=%u pairs=%llu t=%.2fs\n",n,a[n-1],(unsigned long long)pairs,now(&ts)-t0);
  return 0;
}
