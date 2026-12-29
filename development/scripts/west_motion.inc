/* Three upper knobs share a preview. The fourth selects operating mode. */
static void motion45(void *c,int page,const int *v){
    int last=0;
    for(int i=0;i<=70;i++){
        int z;
        if(page==2){
            int a=5+v[0]*22/127,b=5+v[1]*22/127,h=1+v[4]*14/127;
            int k=i*(a+b+h)*128/70;
            int u=k<a*128?k/a:k<(a+h)*128?128:128-(k-(a+h)*128)/b;
            u-=(v[2]-64)*u*(128-u)/8192;
            z=u*16/128;
        }else{
            static const signed char seq[]={-5,6,1,-7,4,-3,7,-4,2,6,-6,3};
            int span=v[3]==1?72:22-v[0]*15/127;
            int j=i/span,k=i%span;
            int glide=1+(span-1)*v[1]/127;
            if(v[3]==3)glide=span;
            int a=seq[j],b=seq[j+1];
            if(v[3]==4){a=(seq[j]+seq[j+1])/2;b=(seq[j+1]+seq[j+2])/2;}
            int y=k>=glide?b:a+(b-a)*k/glide;
            z=8+y*v[4]/127+(v[2]-64)/8;
            if(z<0)z=0;
            if(z>16)z=16;
        }
        if(i)op_line(c,23+i,35+last,24+i,35+z);
        last=z;
    }
}
