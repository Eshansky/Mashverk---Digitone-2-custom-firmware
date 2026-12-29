from pathlib import Path
exec(Path(__file__).with_name('display134.py').read_text().split('fig=[]')[0])
page=2
locked=[]
put(sy['smp_knob_code'],0)
def pic(w,s):
 for i in (20,22):
  words[dr.ids[i]]=w<<8
  words[dr.ids[i+1]]=s<<8
 return render()
def cell(f,i):
 x=33+i*26
 return frozenset((xx-x,zz) for xx,zz in f if x-11<=xx<=x+11 and 7<=zz<=24)
imgs=[]
for w,s in [(0,0),(64,64),(127,127)]:
 a=pic(w,s)
 imgs.append(a)
 for i in (0,1): assert cell(a,i)==cell(a,i+2) and cell(a,i)
png('SUB134',imgs,1,5)
print('PASS paired WRP, SLW graphics')
old=imgs[-1]
for i in range(4):
 sets=[]
 for n in range(128):
  words[dr.ids[20+i]]=n<<8
  f=render()
  assert all(70<=xx<=96 and 7<=zz<=24 for xx,zz in (f^old)) if i==2 else all(22+26*i<=xx<=44+26*i and 7<=zz<=24 for xx,zz in (f^old))
  sets.append(cell(f,i))
 print('control',i,'distinct',len(set(sets)))
 assert len(set(sets))>=16
 words[dr.ids[20+i]]=127<<8
assert render()==old
locked=[dr.ids[18]]
words[dr.ids[18]]=127<<8
alt=render()
assert alt!=old and all(20<=a<=45 and z>=34 for a,z in alt^old)
locked=[]
assert render()==alt
assert not call(sy['wr_lfo_mask'],dr.ids[18])
print('PASS 512 steps within each control, no visible OCT or ghost lock')
