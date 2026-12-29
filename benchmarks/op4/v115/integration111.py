"""Real receiver -> memory snapshot -> UI. Only media, panel and kit host calls are fixtures."""
import os,subprocess
from names import *
import names
import bankemu as em,bridge as br
from hashlib import sha256
import numpy as np
assert file.exists() and file.resolve()==em.CANDIDATE
print('Input',sha256(file.read_bytes()).hexdigest())
prev="""
from bankemu import *
import sys
assert CANDIDATE.read_bytes()==Path('../builds/HW111/DN2-HW111-OS1.11.syx').read_bytes()
d=Disk();mark(d);g=Emu(d)
assert g.boot()[:2]==(4,2)
for j,label in enumerate(['Sub Bass','Hand Clap','Glass Bell 03','Midnight Tape Snare v2','Шорох 05']):
 x=fixture(320+2*j)
 upload(g,x,('/'+label).encode()+bytes(1))
sys.stdout.buffer.write(d.data)
"""
env=dict(os.environ)
env['PYTHONPATH']=str(y.parent/'twin111')+':'+env['PYTHONPATH']
d=em.Disk();old=subprocess.check_output([sys.executable,'-c',prev],env=env)
assert len(old)==len(d.data)
d.data[:]=old; del old
def boot(count):
 global g,m,vis,out
 n=len(d.w)
 g=em.Emu(d,real=True);state=g.boot()
 assert state[:2]==(4,2) and state[4]==count and len(d.w)==n,state
 m=br.new();m.block(br.frame(0).to_bytes())
 vis,out=br.monitor(m)
def sync():
 a=g.symbols['dirty109']
 for j in range(1000):
  if g.rd(a)|g.rd(a+4):br.sync(g,m.s,j&1)
  else:break
 else:raise AssertionError('timed out')
def import_context():
 start=ss['_data_end'];size=ss['_end']-start
 snapshot=g.mem(start,size)
 u.mem_write(start,snapshot)
def readkey(n):
 tmp=0x80065500
 size=call(sy['name110'],n,tmp)
 return bytes(u.mem_read(tmp,size))
def verify(keys):
 import_context()
 for n,key in enumerate(keys,1):
  assert readkey(n)==key,(readkey(n),key)
def audio(n):
 p=br.ini.copy();p[1]=p[5]=63+n
 vis.clear();out.clear();m.block(br.frame(1,p,trig=True).to_bytes())
 return out[-1][1]
def display(z=66,k=1,lock=False):
 names.locked=[oid[k]] if lock else []
 words[oid[k]]=z<<8;event(k+1,1,True);return render()
boot(5)
verify([b'LOADING']*5)
sync()
keys=[b'Sub Bass',b'Hand Clap',b'Glass Bell 03',b'Midnight Tape Snare v2',bytes([152,142,144,142,149])+b' 05']
verify(keys);before=display(65)
print('HW111 virtual media with 5 named entries, no reactivation, zero mount writes. Names match after SHARC ack PASS')
oldaudio=audio(3)
assert np.any(oldaudio)
assert g.ask(32,b'/Hand Clap\0')==b'\1'
keys[1]=b'- EMPTY -'
sync();verify(keys)
after=display(65)
assert before!=after
assert not np.any(audio(2)) and np.array_equal(oldaudio,audio(3))
ops=len(d.w);del g,m;boot(4);sync()
verify(keys)
assert display(65)==after and len(d.w)==ops
assert not np.any(audio(2)) and np.array_equal(oldaudio,audio(3))
print('Deleted 02 by name. 02 shows EMPTY and plays silence, 03 has identical PCM. Identical display after reboot, no writes PASS')
png('before-after',[before,after],2,4)
normal=display(66)
assert normal!=after
assert normal==display(66)
assert display(66,1,True)!=normal
long=display(67)
rev=display(60,5)
event(7,1,True)
reversed_readout=render()
assert reversed_readout!=rev
names.page=1
mix=render()
names.page=0
assert len(d.w)==ops and not g.disk
png('bank',[normal,after,long,reversed_readout],2,4)
em.upload(g,em.fixture(404),b'/Clap v2\0')
keys[1]=b'Clap v2';sync();verify(keys)
assert np.array_equal(oldaudio,audio(3))
print('Slot 02 reused, new name visible; all other names and audio stable PASS')
