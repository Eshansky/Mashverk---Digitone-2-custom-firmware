#pragma once
#include "params.hpp"
namespace op {
enum CarrierMode {Off=0,On=1,Auto=2};
// Monotone cubic through duration anchors, evaluated in log time.
// Static table, independent of sample rate; never computed per audio sample.
struct EnvelopeTable {
 double sec[3][128];
 EnvelopeTable(){
  constexpr int code[]={0,8,16,24,32,40,48,56,64,72,80,96,112,127};
  constexpr double ms[][14]={
   {.75,2,5,10,20,35,60,100,160,250,400,700,1200,2000},
   {3,7,15,28,50,85,150,250,400,650,1000,1600,2600,4000},
   {2,6,14,28,50,85,150,250,400,650,1000,1600,2600,4000}};
  for(int s=0;s<3;s++){
   double y[14],m[14],slope[13];
   for(int i=0;i<14;i++)y[i]=std::log(ms[s][i]);
   for(int i=0;i<13;i++)slope[i]=(y[i+1]-y[i])/(code[i+1]-code[i]);
   m[0]=slope[0];m[13]=slope[12];
   for(int i=1;i<13;i++)m[i]=2/(1/slope[i-1]+1/slope[i]);
   for(int i=0;i<13;i++){
    double h=code[i+1]-code[i];
    for(int k=code[i];k<code[i+1];k++){
     double t=(k-code[i])/h,u=1-t;
     sec[s][k]=.001*std::exp(u*u*(1+2*t)*y[i]+t*t*(1+2*u)*y[i+1]+h*u*t*(u*m[i]-t*m[i+1]));
    }
   }
   sec[s][127]=ms[s][13]*.001;
  }
 }
};
inline const EnvelopeTable times{};
inline double duration(const Patch& p,int idx){
 int id=idx%4,stage=id==3?2:id;
 double base=times.sec[stage][p[idx]];
 if(idx>=48)return base;
 // Compress towards the minimum when TIME < 100%, without flattening low codes.
 double scale=timeScale(p[6]),floor=times.sec[stage][0];
 return scale<1?floor+(base-floor)*scale:base*scale;
}
inline void upgradeTiming(Patch& p){
 p[7]=Auto;
 for(int j=12;j<40;j+=8)for(int k:{0,1,3}){
  int i=j+k,v=p[i];
  double old=std::max(times.sec[k==3?2:k][0],v?.001*std::pow(12000.,(v-1)/126.)*timeScale(p[6]):0.);
  p[i]=nearest(old,[&](int n){Patch tmp=p;tmp[i]=n;return duration(tmp,i);});
 }
 // In single-carrier algorithms the carrier is always A.
 if(p[0]<=3||p[0]==9){
  for(int k:{0,1,3})p[48+k]=nearest(duration(p,12+k),[&](int n){return times.sec[k==3?2:k][n];});
  p[50]=p[14];
 }else{
  p[48]=0;p[49]=64;p[50]=127;p[51]=127;
 }
}
}
