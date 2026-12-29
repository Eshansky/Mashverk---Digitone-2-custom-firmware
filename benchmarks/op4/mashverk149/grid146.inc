/* Read all the first held trig's lanes in one pass. Editing updates all
   selected steps. A lane has the physical encoder number and a value has
   the insert type, so an old tape lock cannot turn into feedback. */
int fxgrid146(void *grid,u32 m,u16 *out,int knob,int base,int delta,int top){
    if(!grid || m>8 || m==5 || knob>=8 || knob< -1)return 0;
    struct held h;
    if(!held_grid146(&h,grid) || h.track!=*(volatile u8*)0x42431a6cu)return 0;
    u32 tag=m<<8;
    if(knob<0){
        if(!out)return 0;
        struct ext e;
        locks_get(h.table,h.track,h.first,&e);
        for(u32 k=0;k<8;k++)if((e.fxmask>>k)&1){
            if((e.fx[k]&0xff00)==tag)out[k]=e.fx[k]&127;
            else e.fxmask &= ~(1u<<k);
        }
        return (int)e.fxmask;
    }
    if(top<0 || top>127 || base<0 || base>127)return 0;
    u32 changed=0;
    for(u32 j=0;j<h.len;j++){
        if(!(BIT_TEST((u8*)grid+600,j)&255))continue;
        u32 was=sl_lock_get(h.table,h.track,j,2+knob);
        int has=(was&0xff80u)==tag;
        u32 next=0xffff;
        if(delta){
            int n=(has?(int)(was&127):base)+delta;
            next=tag|(n<0?0:n>top?top:n);
        }else if(!has)continue;
        if(next!=was){
            if(!sl_lock_set(h.table,h.track,j,2+knob,next))return -1;
            changed=1;
        }
    }
    if(changed){
        ((void (*)(void *, void *))((*(void ***)h.model)[4]))(h.model,0);
        smp_overlay_dirty=1;
    }
    return changed;
}
