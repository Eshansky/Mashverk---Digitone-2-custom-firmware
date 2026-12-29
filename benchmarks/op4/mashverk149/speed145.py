from pathlib import Path
def change(path,edits):
 p=Path(path);s=p.read_text()
 for a,b in edits:
  assert a in s,a
  s=s.replace(a,b,1)
 p.write_text(s)
change("control145.inc",[
("g->source=0;g->note=60;","g->source=0;g->followerHold=0;g->note=60;"),
("if(ev[1]!=1){g->amp=g->filter=0;return 1;}","if(ev[1]!=1){g->amp=g->filter=1;return 1;}"),
("if(note)clearlocks145(g);","if(note)clearlocks145(g);"),
("if(mode==2)x->held=x->sample;", "if(mode==2)x->latch=x->sample;"),
("int sample,held;","int sample,held,latch;"),
("l->sample=l->held=0;", "l->sample=l->held=l->latch=0;"),
("if(mode==2)y=x->held;","if(mode==2)y=x->latch;"),
("if(x->done){", "if(mode<3)x->done=0;\n    if(x->done){"),
("/9216u;","/2560u;"),
("""    if(mode>=3 && ((prior^x->phase)&(mode==4?0x80000000u:0xffffffffu)) &&
        (mode==4?((prior^x->phase)>>31):(speed<0?prior<x->phase:prior>x->phase)))x->done=1;""",
"""    if(mode>=3){
        unsigned span=mode==4?0x80000000u:0xffffffffu;
        if(inc>=span-x->distance){x->done=1;y=0;}
        else x->distance+=inc;
    }"""),
("u32 phase,age,rng;", "u32 phase,age,rng,distance;"),
("l->phase=l->age=l->done=0;", "l->phase=l->age=l->done=l->distance=0;"),
("x->phase=(l[5]&0x7fff)<<17;x->done=0;", "x->phase=(u32)(l[5]&0x7fff)<<17;x->done=x->distance=0;"),
("static void resolve145(", """/* Source can start on an odd address. Copy bytewise, expanding a mask
   only if there are active locks. Destination stays aligned. */
static inline void params145(Group145 *g,const u8 *s,unsigned a,unsigned b){
    u8 *out=(u8 *)(g->param+a);
    const u8 *q=s+20+2*a;
    for(unsigned k=a;k<b;k++){*out++=*q++;*out++=*q++;}
    unsigned bits=g->mask[a>>5]>>(a&31);
    for(unsigned k=a;bits&&k<b;k++,bits>>=1)if(bits&1)g->param[k]=g->locked[k];
}
static void resolve145("""),
("for(unsigned k=1;k<=24;k++)p[k]=get145(g,s,k);","params145(g,s,1,25);"),
("for(unsigned k=65;k<=99;k++)p[k]=get145(g,s,k);","params145(g,s,65,96);params145(g,s,96,100);"),
("if(s[223]!=7){","if(s[223]!=7&&(g->f.phase||(hit&2)||p[79])){"),
])
change('bus145.inc',[('/* A return is indexed by its track and has no synth lane. Only explicit\n   sequenced BUS instruments retain the gated voice/envelope implementation. */','/* Continuous and triggered returns share the same track processor. */')])
change('bus145.py',[
("unit(k);g.stpost(4,0);g.ipass(12,6);i(6,12,'+',0);g.ipass(12,7);i(7,12,'+',6)","unit(k);e('R6 = R6 + R0, DM(I4,M6) = R0;');i(7,7,'+',6)"),
(" f(1,7,'-',6);f(1,1,'*',10);f(6,6,'+',1);f(3,15,'-',6)"," e('F1 = F7 - F6, R2 = DM(32,I1);');e('F1 = F1 * F10, R5 = DM(I1,M6);');f(6,6,'+',1);f(3,15,'-',6)"),
(" g.ldi(2,32,1);g.ldpost(5,1)\n for k in [2,5]:\n  f(0,3,'*',k);f(0,0,'-',k);"," for k in [2,5]:\n  if k==2:f(0,3,'*',k)\n  else:e('F0 = F3 * F5, DM(32,I4) = R2;')\n  f(0,0,'-',k);"),
(" g.sti(32,4,2);g.raw('gainend:');"," g.raw('gainend:');"),
(" g.place('insert')\n for k in range(8):\n  g.ldi(0,11+k,0);c(12,127);"," g.place('insert');c(12,127)\n for k in range(8):\n  g.ldi(0,11+k,0);"),
])
change("chain145.py",[
("e('LCNTR = 32, DO svend UNTIL LCE;');g.ldpost(2,4)","fc(15,.5);e('LCNTR = 32, DO svend UNTIL LCE;');g.ldpost(2,4)"),
("  fc(15,.5);f(12,12,'*',15);","  f(12,12,'*',15);"),
("g.ldpost(0,4);f(0,0,'*',6);c(12,0);e('R0 = FIX F0 BY R12;');","g.ldpost(0,4);f(0,0,'*',6);c(12,0);e('R0 = FIX F0 BY R12;');")
])
