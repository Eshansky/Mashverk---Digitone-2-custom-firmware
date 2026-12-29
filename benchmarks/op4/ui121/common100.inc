/* The gate uses its high bytes and four packed step words. During audition
   keep that pattern alive. H rides in the tag, A..G in seven unused low bytes. */
static inline unsigned machine100(unsigned x){
    return x==0x2000?5:(x&0xf000)==0x5000?4:(x&0x8000)?1:(x&0xf000)==0x4000?2:(x&0xf000)==0x7000?3:0;
}
static inline unsigned lane100(unsigned j){return j==7?13:8+j+(j>=5);}
static inline unsigned knob100(const u16 *v,unsigned j){return v[lane100(j)]&127;}
static inline unsigned limit100(unsigned m,unsigned j){
    if(m==3 && (j==4||j==5))return 1;
    return 127;
}
static inline unsigned tag100(unsigned m){return m==4?0x5000:m==3?0x7000:0x4000;}
