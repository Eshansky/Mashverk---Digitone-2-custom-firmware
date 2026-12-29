static void bus135(void *view,void *c){
    extern u32 group138_view;group138_view=UI_TRACK+1u;
    u8 l=0,r=0;
    int src=GET_VALUE(view,252,&l)&32767,w=GET_VALUE(view,256,&r)&32767;
    char name[8],num[8];vstext(16,0,src,name);vstext(16,1,w,num);
    int wide=(w>>8)*8/127;
    label25(c,33,27,show25(0)?name:"GAIN");
    label25(c,59,27,show25(1)?num:"WID");
    dial25(c,24,34,src>>8,1);
    for(int n=0;n<2;n++){
        int x=59+(n?wide:-wide);
        cycol134(c,x,36,49);
        for(int d=0;d<4 && d<wide;d++){
            int a=x+(n?-d:d);
            cydot134(c,a,36+d);cydot134(c,a,49-d);
        }
    }
    for(int x=50;x<=68;x+=2)cydot134(c,x,42);
    if(l)invert25(c,33,27,26);
    if(r)invert25(c,59,27,26);
    unsigned k=(u32)KIT_POINTER;
    if(k&&UI_TRACK<16){
        int track=(KIT_POINTER+52+1163*UI_TRACK)[84]>>3;
        u32 mask=group138_allow(k,UI_TRACK,(1u<<track)|group138_extra(KIT_POINTER+52+1163*UI_TRACK));
        for(int i=0;i<16;i++){
            int x=78+5*(i&7),y=44-(i>>3)*7;
            for(int h=0;h<4;h++){
                if(mask&(1u<<i))cyline134(c,x,y+h,x+2,y+h);
                else if(h==1)cydot134(c,x+1,y+h);
            }
        }
        label25(c,97,27,"GROUP");
    }
    label25(c,72,10,"YES  EDIT GROUP");
}
