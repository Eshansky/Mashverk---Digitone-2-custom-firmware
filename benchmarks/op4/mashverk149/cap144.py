from pathlib import Path
def install(root):
 p=root/'sampler/guard.c'
 s=p.read_text()
 def once(a,b):
  nonlocal s
  assert s.count(a)==1
  s=s.replace(a,b)
 once('static int gr_up D = 0;', 'static int gr_up D = 0;\nstatic u32 bus_limit144 D = 0;')
 once('    int old = SOUND_TYPE(track);','''    int old = SOUND_TYPE(track);
    if (type == 19 && old != 19) {
        unsigned buses = 0;
        for (unsigned j=0; j<16; ++j) {
            if (SOUND_TYPE(j) == 19 && ++buses == 4) {
                extern int smp_overlay_dirty;
                bus_limit144=1; gr_at=NOW; gr_up=1;
                smp_overlay_dirty=1;
                return 0;
            }
        }
    }''')
 once('    gr_refused++;','    bus_limit144=0;\n    gr_refused++;')
 once('    TEXT(c, FONT, 64, 38, CENTRED, "%s", "DSP LIMIT");','''    if (bus_limit144) {
        TEXT(c, FONT, 64, 34, CENTRED, "%s", "BUS LIMIT");
        TEXT(c, FONT, 64, 22, CENTRED, "%s", "4 PER PATTERN");
        return;
    }
    TEXT(c, FONT, 64, 38, CENTRED, "%s", "DSP LIMIT");''')
 p.write_text(s)
