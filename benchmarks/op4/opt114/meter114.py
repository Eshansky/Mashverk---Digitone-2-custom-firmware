"""Count old vs new audio buffer addresses in a private CSim clone, no pointer injection."""
from sharc114 import *
import sys,struct,json
from pathlib import Path
import candidate114 as pack
# Instrument the two C data-memory functions without altering their results.
dest=root/'meter'
dest.mkdir(exist_ok=True)
s=Path(e.simc.__file__).read_text().replace('CDEF = """','CDEF = """\nvoid clear114(void);\nuint32_t hits114(int key);')
c=Path(e.simc.SRC).read_text()
r='static u32 mem_r(Sim *s, u32 a, int size, int sx) {'
w='static void mem_w(Sim *s, u32 a, u32 v, int size) {'
assert c.count(r)==c.count(w)==1
c=c.replace(r,'''static unsigned counts114[6];
void clear114(void) {memset(counts114,0,sizeof(counts114));}
uint32_t hits114(int key){return counts114[key];}
static inline void acc114(u32 a,int w) {
 if(a>=0x804ad390u && a<0x804ad790u) counts114[w]++;
 if(a>=0x200ac400u && a<0x200ac800u) counts114[2+w]++;
 if(a>=0x80000000u && (a < 0x80ef0000u || a >= 0x80f10000u)) counts114[4]++;
 if(a>=0x20000000u && a<0x20200000u) counts114[5]++;
}
'''+r+'\n    acc114(a,0);').replace(w,w+'\n    acc114(a,1);')
(dest/'simc_core.c').write_text(c)
(dest/'count114.py').write_text(s)
sys.path.insert(0,str(dest))
sys.path.append(str(Path.home()/'.cache/codex-runtimes/codex-primary-runtime/dependencies/python/lib/python3.12/site-packages'))
import count114 as cm
def pair():
 return e.sf.Frame(e.image,e.W/'c-113a-main.snap.gz',cls=cm.CSim),new114(cm.CSim)
def meter(x,buf):
 cm.lib.clear114()
 n=x.block(buf)
 return [n]+[int(cm.lib.hits114(i)) for i in range(6)]
if __name__=='__main__':
 # Same 4 stock and 11 custom machines. Keep poison around L2 and in retired DDR.
 first,second=pair()
 mem=second.s.mem
 marks={a:0x7fcab114 for start,end in [(pack.code+128,pack.start),(pack.start+pack.size,pack.start+pack.size+256),(pack.old+1024,pack.old+2048)] for a in range(start,end,4)}
 assert not any(mem.r(a) for a in marks)
 for a,v in marks.items():mem.w(a,v)
 home=root
 stage1,stage2=capture(first),capture(second)
 hist=[]
 src=(root.parent/'resources113a/route_compare.py').read_text()
 exec(src[src.index('stream=list'):src.index(' frame=f.to_bytes()')]+"""
 frame=setup(f,i).to_bytes()
 l=meter(first,frame);r=meter(second,frame)
 assert l[1:3]==r[3:5] and r[1:3]==l[3:5]==[0,0] and min(l[1:3])>0,(i,l,r)
 hist.append([i,*l,*r])
 mix,tracks=verify(first,second,stage1,stage2)
 for j,row in enumerate(tracks):
  if np.any(row):seen.add(t[j])
 assert all(mem.r(a)==v for a,v in marks.items()),i
""")
 assert len(seen)==15 and len(hist)==160
 np.savetxt(root/'traffic.csv',hist,delimiter=',',fmt='%d',header='frame,'+','.join(hw+'_'+s for hw in ('113a','114') for s in ('ins','ddr_read_tracks','ddr_write_tracks','l2_read_tracks','l2_write_tracks','ddr','l2')),comments='')
 tot=np.sum(np.array(hist)[:,2:4],axis=1)
 print('DDR accesses replaced by L2',min(tot),max(tot),sum(tot))
 print('Master + 16 tracks, 160 blocks, 15 active engines, protected L2 boundaries, retired DDR untouched PASS')
