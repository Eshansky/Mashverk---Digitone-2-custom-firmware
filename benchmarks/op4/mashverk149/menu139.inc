static void menu139(void *c){
    int shift=seq139.mode==1;
    TEXT(c,FONT,3,56,0,shift?"TRANSPOSE":"TRANSFORM");
    TEXT(c,FONT,109,56,0,"T%d",seq139.track+1);
    RECT(c,0,54,127,63,-1);
    int n=seq139.value;
    if(shift){
        TEXT(c,FONT,64,40,2,n>0?"+%d SEMITONES":"%d SEMITONES",n);
        for(int i=-36;i<=36;i+=3){
            int x=64+3*i/2;
            RECT(c,x,29,x,29+(i%12?1:5),1);
        }
        int x=64+3*n/2;
        RECT(c,10,27,118,27,1);
        RECT(c,x-1,25,x+1,35,-1);
        TEXT(c,DIGIT,64,14,2,"UP/DN  1    L/R  12");
    }else{
        static const char *const group[]={"PLACEMENT","PLACEMENT","NOTE","TRIG LENGTH","MICRO TIMING","VELOCITY","VELOCITY","VELOCITY","VELOCITY"};
        static const char *const how[]={"RANDOMIZE","REVERSE","RANDOMIZE","RANDOMIZE","RANDOMIZE","RANDOMIZE","RAMP UP","RAMP DOWN","UNLOCK"};
        int base=n<=2?0:n>=6?4:n-2;
        for(int i=0;i<5;i++){
            int j=base+i,y=45-8*i;
            TEXT(c,DIGIT,4,y,0,group[j]);
            TEXT(c,DIGIT,73,y,0,how[j]);
            if(j==n)RECT(c,1,y-1,122,y+5,-1);
        }
        RECT(c,125,12,125,50,1);RECT(c,124,40-base*7,126,50-base*7,1);
    }
    RECT(c,0,10,127,10,1);
    TEXT(c,DIGIT,64,2,2,seq139.error==1?"NO TRIGS":seq139.error?"CHECK PATTERN":"YES APPLY   NO BACK");
}
