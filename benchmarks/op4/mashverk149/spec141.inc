static void sp141(void *view,void *c){
    int v[2];u8 lock[2]={0};char buf[10];
    for(int j=0;j<2;j++){
        int x=33+26*j,word=GET_VALUE(view,spids[16+j],&lock[j])&65535;
        v[j]=(word>>8)&127;
        vstext(14,16+j,word,buf);
        label25(c,x,27,show25(j)?buf:vs_short[1][16+j]);
        if(j==0){
            int d=(v[0]-64)*4/63;
            for(int h=-1;h<=1;h++){
                int base=x+h*5;
                for(int y=36;y<=49;y+=3)px(c,base,y);
                int end=h==0?50:h<0?45:42;
                for(int a=0;a<2;a++)column(c,base+d+a,36,end);
            }
            op_line(c,x-10,34,x+10,34);
        }else{
            for(int h=0;h<7;h++){
                int z=(h%3==2)?14-(14*v[1]+63)/127:14;
                column(c,x-9+3*h,36,36+z);
            }
        }
        if(lock[j])invert25(c,x,27,26);
    }
    for(int j=2;j<4;j++)bitmap25(c,0x446452a8,25+26*j,34);
    /* Guide marks stay at the harmonic positions. Filled stems move. */
    for(int k=0;k<8;k++){
        u8 flag=0;
        int h=(GET_VALUE(view,spids[8+k],&flag)>>8)&127;
        int base=31+12*k,d=k?((v[0]-64)*6/63):0,x=base+d;
        if(k==2||k==5)h=(h*(127-v[1])+63)/127;
        for(int y=5;y<=21;y+=3)px(c,base,y);
        if(h)for(int a=-1;a<=1;a++)column(c,x+a,4,4+(h*17+63)/127);
        op_line(c,base-1,1,base+1,1);
    }
    op_line(c,23,3,121,3);
}
