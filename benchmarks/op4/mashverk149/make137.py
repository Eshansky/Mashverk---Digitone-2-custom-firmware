from pathlib import Path
p=Path('mod136.py');s=p.read_text()
s=s.replace("  edit(t/'widget.c'",'''  edit(t/'page.c','static void build(void);',data('labels137.inc')+'\\nstatic void build(void);')
  edit(t/'page.c','    return (u32)lfo4_page_record;',"""    u32 kit=*(volatile u32 *)0x800052a0u;
    u32 tr=*(volatile u8 *)0x42431a6cu;
    if(tr<16 && kit>=0x40000400u && kit<=0x46800000u-52u-16u*1163u)
        labels137(ext_get(kit+52u+tr*1163u,6)&31);
    return (u32)lfo4_page_record;""")
  edit(t/'widget.c' ''').replace("'widget.c' ,","'widget.c',")
s=s.replace("data('moddraw136.inc')+","'extern void labels137(unsigned);\\n'+data('meterui137.h')+data('moddraw136.inc')+")
s=s.replace("    if(source>16)source=0;","    if(source>16)source=0;\n    labels137(source);")
s=s[:s.index("  edit(c,'        ((Cell)vt[180/4])'")]+s[s.index("  edit(c,'    ((Graph)0x400654ac)"):]
p.write_text(s)
p=Path('meterui137.h');s=p.read_text().replace('16384)>>14','16384)>>13');p.write_text(s)
p=Path('panel131.py');s=p.read_text().replace("(base/'clock134.inc').read_text()", "(base/'meterui137.h').read_text()+(base/'uiwatch137.inc').read_text()+(base/'clock134.inc').read_text().replace('if(!cy_watch134)return 0;', 'if(follow_dirty137())return 1;\\n    if(!cy_watch134)return 0;')").replace('cy_painted134=0;cy_title134=0;','cy_painted134=0;cy_title134=0;FD137->shown=0;');p.write_text(s)
p=Path('lab97.py');s=p.read_text().replace("if not file.exists():file=y/'stage136/DN2-HW136-OS1.11.syx'","");p.write_text(s)
