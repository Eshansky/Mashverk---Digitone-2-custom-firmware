void select97(u32 sound,u32 holder,u32 which){
    if(!sound||which>3)return;
    const u8 *initial=which==3?init100[1]:init100[0];
    u32 was=machine100(ext_get(sound,13));
    if(was==which)return;
    /* Clear the active tag before repurposing low bytes. */
    if(was>=2 || which>=2){
        ext_set(sound,13,0);
        for(u32 j=0;j<7;j++){
            unsigned k=lane100(j);
            ext_set(sound,k,(ext_get(sound,k)&0xff00)|(which>=2?initial[j]:0));
        }
    }
    ext_set(sound,13,which>=2?tag100(which)|initial[7]:which?0xb053:0);
    announce(sound,holder);
}
