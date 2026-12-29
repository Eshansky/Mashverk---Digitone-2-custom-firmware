#pragma once
#include "envelope.hpp"
#include <array>
#include <cmath>
#include <algorithm>
#include <cstdint>
#include <atomic>
namespace op {
using namespace std;
constexpr double tau=6.283185307179586;

// For each operator A..D, a mask of higher operators modulating its phase.
struct Route{int in[4],out;const char* name;};
constexpr Route routes[]={
 {{2,4,8,0},1,"Serial"},{{2,12,0,0},1,"Double mod"},{{10,4,0,0},1,"Branch"},
 {{6,8,8,0},1,"Diamond"},{{2,0,8,0},5,"Dual"},{{8,8,8,0},7,"Triple carrier"},
 {{0,0,8,0},7,"Hybrid"},{{0,0,0,0},15,"Additive"},{{0,4,8,0},3,"Stack + sub"},
 {{14,0,0,0},1,"Triple mod"},{{4,4,8,0},3,"Cascade split"},{{0,12,0,0},3,"Parallel stack"}};
inline bool carrierEnvelope(const Patch& p){
 int mask=routes[p[0]].out;
 return p[7]==On||(p[7]==Auto&&(mask&(mask-1)));
}
inline double detuneFactor(const Patch& p,int j){
 return p[j]?1:exp2(cents(p[4])*((j/8)%2?-1:1)/1200.);
}
inline double effective(const Patch& p,int j){return tuned(p,j)*detuneFactor(p,j);}
inline Patch preset(int n){
 Patch p={4,15,3,0,64,100,64,0};
 auto set=[&](int i,int ratio,int level,int a,int d,int s,int r,int wave=0){
 int j=8+i*8;tune(p,j,ratio*.01);p[j+3]=level;p[j+4]=a;p[j+5]=d;p[j+6]=s;p[j+7]=r;p[40+i]=wave;};
 set(0,100,110,1,100,58,81);set(1,100,50,0,85,9,65);
 set(2,200,58,0,93,26,78);set(3,1400,36,0,72,0,66);
 if(n==1){p[0]=8;p[1]=46;set(0,50,80,0,65,90,35);set(1,100,99,0,72,90,38);set(2,100,69,0,71,23,42);set(3,200,61,0,65,12,33);}
 if(n==2){p[0]=3;p[1]=12;set(0,100,112,0,112,5,97);set(1,350,55,0,97,5,78);set(2,201,43,0,91,5,76);set(3,100,30,0,69,0,59);p[32]=1;tune(p,32,1130);}
 if(n==3){p[0]=5;p[3]=3;p[4]=77;set(0,100,93,75,95,89,101,1);set(1,150,64,78,101,89,104);set(2,200,66,79,106,82,102);set(3,50,26,86,99,67,92);}
 if(n==4){p[0]=0;p[1]=0;for(int i=0;i<4;i++)set(i,100,i?0:100,0,70,100,60);}
 if(n==5){
  p[0]=0;p[1]=0;
  set(0,50,116,0,69,0,58); set(1,300,49,0,53,0,48);
  set(2,100,0,0,53,0,48);set(3,100,0,0,53,0,48);
 }
 upgradeTiming(p);return p;
}
struct Env{
 enum Stage{attack,decay,sustain,release,off} stage=off;
 double x=0,start=0,t=0;
 void up(){if(stage<release){stage=release;start=x;t=0;}}
 double step(double a,double d,double s,double r){
  switch(stage){
  case attack:x=min(1.,t+=a);if(x>=1){stage=decay;t=0;}break;
  case decay:
   // Normalized exponential: reach sustain exactly at D, with no residual jump.
   x=s+(x-s)*d-(1-s)*(1-d)/99.;
   if(x<=s+1e-10){x=s;stage=sustain;}
   break;
  case sustain:x=s;break;
  case release:x=start*max(0.,1-(t+=r));if(x<=0){stage=off;x=0;}break;
  case off:break;
  }return x;
 }
};
struct Osc{double phase=0,y1=0,y2=0,pink[3]={};Env env;};
struct Voice{
 Env master;double envMix[4]{};Osc o[4];int key=-1,ch=0;bool held=false;uint64_t age=0;
 double tail=0,last=0;
 void release(){held=false;master.up();for(auto& x:o)x.env.up();}
};
struct Param{double mul,level,a,d,s,r;bool fixed;int wave;};
struct Engine{
 double rate=48000,bend[17]={},gain=.6;
 Patch p=preset(0);Voice v[16];Param q[4],master{};double target[4]{},slew;bool pedal[17]={};
 uint64_t counter=0,clock=0;uint32_t seed=1234567;int faults=0;
 double sine[4097];
 Engine(){for(int i=0;i<=4096;i++)sine[i]=sin(tau*i/4096);update();}
 static double wrap(double x){return x-floor(x);}
 double random(){seed^=seed<<13;seed^=seed>>17;seed^=seed<<5;return seed/4294967296.;}
 void update(){
  slew=1./(.002*rate);
  auto envelope=[&](Param& z,int j){
   auto time=[&](int n){return max(1.,round(rate*duration(p,j+n)));};
   z.a=1/time(0);z.d=exp(-log(100.)/time(1));z.s=p[j+2]/127.;z.r=1/time(3);
  };
  envelope(master,48);
  for(int i=0;i<4;i++){
   int j=8+i*8;auto& z=q[i];z.fixed=p[j];z.wave=p[40+i];
   z.mul=effective(p,j)/rate;
   z.level=p[j+3]/127.;
   envelope(z,j+4);
   target[i]=(!(routes[p[0]].out&(1<<i))||carrierEnvelope(p))?1.:0.;
  }
 }
 void panic(){for(auto& w:v)w=Voice{};for(auto& b:bend)b=0;for(auto& s:pedal)s=false;}
 int active()const{int n=0;for(auto& w:v)n+=w.key>=0;return n;}
 void note(int ch,int k,bool on){
  if(!on){for(auto& w:v)if(w.key==k&&w.ch==ch&&w.held){w.held=false;if(!pedal[ch])w.release();}return;}
  Voice* w=&v[0];
  for(auto& u:v){
   if(u.key<0){w=&u;break;}
   if(u.held<w->held||(u.held==w->held&&u.age<w->age))w=&u;
  }
  w->master=Env{};w->master.stage=Env::attack;
  w->tail=w->last;w->age=++counter;w->key=k;w->ch=ch;w->held=true;
  for(int i=0;i<4;i++){
   auto& o=w->o[i];bool car=routes[p[0]].out&(1<<i);
   bool reset=p[3]==0||(p[3]==1&&car)||(p[3]==2&&!car);
   double ph=reset?p[44+i]/128.:p[3]==4?random():wrap(clock*q[i].mul*(q[i].fixed?1:440*exp2((k-69+bend[ch])/12.)));
   w->envMix[i]=target[i];o=Osc{};o.phase=ph;o.env.stage=Env::attack;
  }
 }
 void midi(int status,int a,int b){
  int ch=(status&15)+1;
  switch(status&240){
   case 128:case 144:note(ch,a,(status&240)==144&&b);break;
   case 224:bend[ch]=((b*128+a)-8192)/4096.;break;
   case 176:
    if(a==64||a==123||a==120||a==121){
     pedal[ch]=a==64&&b>=64;
     if(a==121)bend[ch]=0;
     for(auto& w:v)if(w.ch==ch){
      if(a==120)w=Voice{};
      else if(a==123||(!pedal[ch]&&!w.held))w.release();
     }
    }break;
  }
 }
 double wave(int type,double x,Osc& o){
  x=wrap(x);double u=x*4096;int i=min(4095,int(u));
  double s=sine[i]+(u-i)*(sine[i+1]-sine[i]);
  switch(type){
   case 1:return 1-4*abs(x-.5);case 2:return 2*x-1;case 3:return x<.5?1:-1;
   case 4:return max(0.,s);case 5:return abs(s);case 6:return x<.25?1:-1;case 7:return x<.125?1:-1;
   case 8:return random()*2-1;
   case 9:{double n=random()*2-1;auto t=o.pink;
    t[0]=.99765*t[0]+n*.099046;t[1]=.963*t[1]+n*.2965164;t[2]=.57*t[2]+n*1.05269;
    return clamp((t[0]+t[1]+t[2]+.1848*n)*.23,-1.,1.);}
   default:return s;
  }
 }
 double dc=0,prev=0;
 void render(float* dst,int n){
  fill_n(dst,n,0.f);auto& route=routes[p[0]];
  double fm=p[5]*.01,fb=p[1]?exp2((p[1]-127)/18.)*.25:0;
  for(auto& w:v)if(w.key>=0){
   double hz=440*exp2((w.key-69+bend[w.ch])/12.),inc[4];
   for(int i=0;i<4;i++)inc[i]=min(.49,q[i].mul*(q[i].fixed?1:hz));
   for(int f=0;f<n;f++){
    double mix=0;bool alive=false;
    for(int i=3;i>=0;i--){
     auto& o=w.o[i];auto& z=q[i];double m=0;
     for(int j=i+1;j<4;j++)if(route.in[i]&(1<<j))m+=w.o[j].y1;
     double phase=o.phase+fm*m+(p[2]==i?fb*(o.y1+o.y2):0);
     o.phase+=inc[i];if(o.phase>=1)o.phase-=1;
     double env=o.env.step(z.a,z.d,z.s,z.r);
     auto& weight=w.envMix[i];weight+=clamp(target[i]-weight,-slew,slew);
     double amp=z.level*(1+weight*(env-1));
     o.y2=o.y1;o.y1=amp*wave(z.wave,phase,o);
     if(route.out&(1<<i)){mix+=o.y1;alive|=weight<1||o.env.stage!=Env::off;}
    }
    mix*=w.master.step(master.a,master.d,master.s,master.r);
    alive&=w.master.stage!=Env::off;
    w.last=mix+w.tail;w.tail*=.99;
    dst[f]+=w.last;
    if(!alive&&abs(w.tail)<1e-6){w=Voice{};break;}
   }
  }
  clock+=n;
  for(int f=0;f<n;f++){
   double x=dst[f]*gain*.29;dc=x-prev+.9987*dc;prev=x;
   if(!isfinite(dc)){dc=prev=0;faults++;panic();}
   dst[f]=float(dc/sqrt(1+dc*dc));
  }
 }
};
}
