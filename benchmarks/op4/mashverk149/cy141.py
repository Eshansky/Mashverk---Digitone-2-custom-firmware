from pathlib import Path
s=Path('../wt140r/kernel.py').read_text()
s=s.replace('CODE=0x200e7c00','CODE=0x200e6000').replace('  if j==18:continue','').replace('3,4,7,11,12,15,18,19','3,4,7,11,12,15,18,19')
a=s.index(' def pitch():');b=s.index(' def mix():',a)
pitch=s[a:b];s=s[:a]+s[b:]
s=s.replace(" # The mix is voice private",pitch+""" # Use OSC1 as the master even with zero level or no wavetable loaded.
 # Keep the phase overshoot at each crossing in Q30 and scale by f2/f1.
 # Work is entirely skipped for the default, free-running pair.
 ctl(4,18);c(12,64);g.e('COMP(R4,R12);');g.jump('LT','unsynced')
 ctl(5,0);pitch();k(4,'*',2**30);g.trunc(9,4);put(15,9)
 k(4,'MAX',1);M.recip(g,4,4);put(12,4)
 ctl(5,8);pitch();k(4,'*',2**30);get(5,12);f(6,4,'*',5)
 g.ld(0,C['sbase']);g.seti(2,0);g.ldi(8,14,2);g.lsh(8,8,2);g.lsh(8,8,-2)
 c(12,SCR+64);g.seti(1,12);get(9,15);c(10,1<<30);c(12,0)
 g.e('LCNTR = 32, DO syncend UNTIL LCE;')
 i(8,8,'+',9);i(0,8,'-',10);g.e('IF GE R8 = PASS R0;')
 g.float_(1,0,12);f(1,1,'*',6);g.trunc(1,1)
 g.e('R0 = PASS R0;');g.e('IF LT R1 = PASS R12;')
 # zero means no reset. encode an exact zero phase as 1, then subtract it.
 g.e('IF GE R1 = R1 + 1;');g.raw('syncend:');g.stpost(1,1)
 put(13,8)
 g.place('unsynced')
 # The mix is voice private""")
a=s.index(" g.e('LCNTR = 32, DO wtend");b=s.index(" g.place('empty');",a)
loop=s[a:b].split(";g.sti(14,2,8);g.jump('','nextosc')")[0]
loop=loop.replace("g.e('LCNTR = 32, DO wtend UNTIL LCE;')","g.e(f'LCNTR = 32, DO wtend{mode} UNTIL LCE;')").replace("'wtend:'","f'wtend{mode}:'").replace("'odd'","f'odd{mode}'").replace("'adjacent'","f'adjacent{mode}'")
loop=loop.replace("i(8,8,'+',9);f(14", """i(8,8,'+',9)
 if mode:
  g.ldpost(5,5);g.e('R5 = R5 - 1;');g.e('IF GE R8 = PASS R5;')
 f(14""")
s=s[:a]+""" def pcm141(mode):
"""+'\n'.join(' '+line for line in loop.splitlines())+"""
 get(0,1);g.ifz(0,'EQ',lambda:g.jump('','free141'))
 ctl(0,18);c(12,64);g.e('COMP(R0,R12);');g.jump('LT','free141')
 c(12,SCR+64);g.seti(5,12);pcm141(1);g.jump('','store141')
 g.place('free141');pcm141(0)
 g.place('store141');g.sti(14,2,8);g.jump('','nextosc')
"""+s[b:]
s=s.replace(" ctl(4,17);"," ctl(4,18);c(12,64);g.if_(4,'GE',12,lambda:(get(8,13),g.sti(14,2,8)),kind='i')\n ctl(4,17);")
# Prevent signed overflow on non-crossing negative values by clamping before conversion.
s=s.replace('g.float_(1,0,12);f(1,1', "i(1,0,'MAX',12);g.float_(1,1,12);f(1,1")
s=s.replace("g.e('IF GE R1 = R1 + 1;')","g.e('IF GE R1 = R1 + 1;')")
Path('kernel.py').write_text(s)
