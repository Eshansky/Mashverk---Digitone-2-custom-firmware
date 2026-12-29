from pathlib import Path
def panel():
 base=Path(__file__).resolve().parent
 def read(n):return (base/n).read_text()
 s=Path('scripts/perf77.c').read_text()
 def edit(a,b):
  nonlocal s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 edit('static void reset(void){',read('group138.h')+read('group138.inc')+read('transform139.inc')+'static void reset(void){')
 edit('    if(type==1){','    if(type==1 && destination138 && !live77.page && key>=1 && key<=8)return 1;\n    if(type==1){')
 edit('    if(!live77.page || smp_question_up())return 0;', '''    if(!live77.page && !smp_question_up() && (key139(key,func)||edit138(key,func))){
        live77.held[idx]|=bit;return 1;
    }
    if(!live77.page || smp_question_up())return 0;''')
 edit('    return live77.page==2?', '    if(destination138 && !live77.page)return 0x20000u|draft138;\n    return live77.page==2?')
 edit('static void track_page(void *c){',read('grid138.inc')+read('menu139.inc')+'static void track_page(void *c){')
 edit('    if(!n)return 0;', '''    if(destination138 && (n||destination138!=current138()||owner138!=*(volatile u32*)0x42c5a9a0u))destination138=0;
    if(seq139.mode&&(n||!same139()||smp_question_up()))seq139.mode=0;
    if(!n&&!destination138&&!seq139.mode)return 0;''')
 edit('    int k=live77.last;', '    if(seq139.mode){menu139(c);return 1;}\n    if(destination138){grid138(c);return 1;}\n    int k=live77.last;')
 edit('    u32 sig=lights();\n    if(sig!=', '    if(destination138 && notice139 && PERF_NOW-at139>=2000u){notice139=0;smp_overlay_dirty=1;}\n    u32 sig=lights();\n    if(sig!=')
 edit('    if(type==1 && destination138', '    if(type==1 && seq139.mode){\n        int d=(signed char)it[8];\n        if(key>=1&&key<=9&&d)delta139(d<0?-1:1);\n        return 1;\n    }\n    if(type==1 && destination138')
 edit('    if(live77.held[idx]&bit){',"""    if(live77.held[idx]&bit){
        if(seq139.mode==2&&(key==11||key==14)&&(flags&25)==9&&!func&&!smp_question_up()&&same139())
            delta139(key==11?-1:1);""")
 return s
