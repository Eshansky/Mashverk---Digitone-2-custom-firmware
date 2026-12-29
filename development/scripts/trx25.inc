    {
        extern void trx_cell25(void *,int,const char *,int,const char *,int);
        for(int i=0;i<8;i++){
            int n=(nib>>(28-4*i))&15;
            u32 id=wr_ids[page][i];
            if(!(n&1)||!id){trx_cell25(c,i,0,0,0,0);continue;}
            char code[3]={(char)mach[7],(char)mach[8],0};
            trx_cell25(c,i,NAME_SHORT_OF(id),knob(view,id),id==PERC_TYPE_ID?code:0,locked(view,id));
        }
        ((void(*)(void *,void *,int))(*(u32 **)view)[46])(view,c,0);
        ((void(*)(void *,void *,int,int,int))0x4006598a)(view,c,2,page,7);
        return 1;
    }
