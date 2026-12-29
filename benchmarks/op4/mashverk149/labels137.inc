/* Page lookup and the draw callback may be separated by a track change.
   Bind the display names on both paths. Keep destinations and storage intact. */
void labels137(unsigned src){
    static const struct {u32 len,cap,refs;char text[13];} title[2]={
        {12,12,0xffffffff,"Mod Envelope"},
        {12,12,0xffffffff,"Env Follower"}
    };
    const unsigned mode=src&&src<=16;
    u32 heading=(u32)title[mode].text;
    if(!lfo4_page_record[0]||lfo4_page_record[0]==heading)return;
    lfo4_page_record[0]=heading;lfo4_page_record[1]=heading;
    const char **b=(const char **)(0x468fffccu+60u*322u+40u);
    const char **c=(const char **)(0x468fffccu+60u*323u+40u);
    b[0]=mode?"Hold Time":"Decay Time";b[2]=mode?"HOLD":"DEC";
    c[0]=mode?"Sensitivity":"Sustain Level";c[2]=mode?"SENS":"SUS";
}
