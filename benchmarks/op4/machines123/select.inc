void select97(u32 sound,u32 holder,u32 which){
    if(!sound||which>7)return;
    const u8 *initial=init100[which>=6?which-3:which>=2&&which<=4?which-2:0];
    u32 was=machine100(ext_get(sound,13));
    if(was==which)return;
    if(which==5){
        ext_set(sound,13,0x2000);
        for(unsigned j=8;j<20;j++)if(j!=13)ext_set(sound,j,ext_default[j]);
        announce(sound,holder);return;
    }
    /* Clear the active tag before repurposing low bytes. */
    if((was>=2&&was!=5) || which>=2){
        ext_set(sound,13,0x2000);
        for(u32 j=0;j<7;j++){
            unsigned k=lane100(j);
            ext_set(sound,k,(ext_get(sound,k)&0xff00)|(which>=2?initial[j]:0));
        }
    }
    ext_set(sound,13,which>=2?tag100(which)|initial[7]:which?0xb053:0);
    announce(sound,holder);
}
