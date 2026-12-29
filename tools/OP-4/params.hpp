#pragma once
#include <array>
#include <algorithm>
#include <cmath>
#include <cstdint>
namespace op {
using Patch=std::array<uint8_t,52>;
using Legacy=std::array<int32_t,48>;
static_assert(sizeof(Patch)==52);
constexpr int lo(int){return 0;}
constexpr int hi(int i){
 constexpr int global[]={11,127,3,4,127,127,127,2};
 return i<8?global[i]:i<40?(i%8?127:1):i<44?9:127;
}
inline bool valid(const Patch& p){
 for(int i=0;i<52;i++)if(p[i]>hi(i))return false;
 return true;
}
// Signed displacement. Keep one-cent steps near the centre, reach ±100 at the ends.
inline double cents(int v){
 int n=v-64,a=std::abs(n);
 return a<=32?n:std::copysign(32.+(a-32)*68./(n<0?32:31),n);
}
inline double timeScale(int v){return v<=64?std::pow(10.,(v-64)/64.):std::exp2((v-64)/31.5);}
inline double freq(bool fixed,int v){
 if(fixed)return v<=87?440*std::pow(4400.,(v-87)/87.):440*std::pow(20000./440,(v-87)/40.);
 return (v+1)*.25;
}
inline int ratioCode(double ratio){
 return int(std::round(std::clamp(ratio,.25,32.)*4))-1;
}
inline double previousRatio(int v){
 if(v<=36)return std::exp2((v-36)/12.);
 if(v==37)return 1.0625;
 if(v<=61)return 1+(v-37)*.125;
 if(v==62)return 4.25;
 if(v<=72)return 4+(v-62)*.5;
 return v-63;
}
inline void upgradeRatio(Patch& p){
 for(int j=8;j<40;j+=8)if(!p[j])p[j+1]=ratioCode(previousRatio(p[j+1]));
}
inline double tuned(const Patch& p,int j){
 return freq(p[j],p[j+1])*std::exp2(cents(p[j+2])/1200.);
}
template<class F> inline int nearest(double target,F scale){
 int best=0;
 for(int i=1;i<128;i++)if(std::abs(scale(i)-target)<std::abs(scale(best)-target))best=i;
 return best;
}
inline void tune(Patch& p,int j,double f){
 bool fixed=p[j];
 int v=nearest(std::log2(f),[=](int n){return std::log2(freq(fixed,n));});
 p[j+1]=v;p[j+2]=nearest(1200*std::log2(f/freq(fixed,v)),cents);
}
inline bool migrate(const Legacy& a,Patch& dest){
 constexpr int globals[]={11,127,3,4,100,127,400,0};
 constexpr int osc[]={1,6400,100,127,127,127,127,127};
 Patch p{};
 for(int i=0;i<48;i++){
  int minimum=i==6?10:(i==4||(i>=8&&i<40&&i%8==2))?-100:0;
  int maximum=i<8?globals[i]:i<40?osc[i%8]:i<44?9:359;
  if(a[i]<minimum||a[i]>maximum)return false;
  if(a[i]>=0&&a[i]<=127)p[i]=a[i];
 }
 p[4]=nearest(a[4],cents);p[6]=nearest(a[6]*.01,timeScale);
 for(int j=8;j<40;j+=8){
  double f=a[j]?.1*std::pow(200000.,a[j+1]/6400.):std::max(.125,a[j+1]*.01);
  tune(p,j,f*std::exp2(a[j+2]/1200.));
 }
 for(int i=44;i<48;i++)p[i]=int(std::round(a[i]*128./360))%128;
 if(!valid(p))return false;
 dest=p;return true;
}
}
