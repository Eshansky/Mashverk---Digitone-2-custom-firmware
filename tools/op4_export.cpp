#include "OP-4/synth.hpp"
#include <cstdio>
#include <cassert>
using namespace op;
int main(int argc,char** argv){
 assert(argc==3);
 FILE* out=fopen(argv[1],"wb");assert(out);
 Patch patch{};
 FILE* f=fopen(argv[2],"rb"); assert(f && fread(patch.data(),1,52,f)==52 && valid(patch)); fclose(f);
 for(auto& rt:routes){
  float a[16]={};
  for(int i=0;i<4;i++){
   a[i]=bool(rt.out&(1<<i));
   for(int j=i+1;j<4;j++)a[4+i*3+j-1]=bool(rt.in[i]&(1<<j));
  }
  a[15]=!(rt.out&(rt.out-1));fwrite(a,4,16,out);
 }
 for(int k=0;k<9;k++)for(int v=0;v<128;v++){
  float a[]={float(freq(true,v)/48000),float(freq(false,v)),float(exp2(cents(v)/1200)),float(exp2(-cents(v)/1200)),float(timeScale(v)),
  float(48000*times.sec[0][v]),float(48000*times.sec[1][v]),float(48000*times.sec[2][v]),float(v?exp2((v-127)/18.)*.25:0)};
  fwrite(a+k,4,1,out);
 }
 fclose(out);
}
