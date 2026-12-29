from pathlib import Path
exec(Path(__file__).with_name('seq139.py').read_text().split("print('Active'")[0])
# Only replace the blocking RTOS receive with the address of a prepared item.
# Run the full deployed smp_ui_pop: its FUNC latch, dispatch and release paths.
u.mem_write(0x40001928,bytes.fromhex('202f00044e75'))
u.ctl_remove_cache(0x40001928,0x40001930)
def event(code,v,consumed,typ=0):
 u.mem_write(ev,struct.pack('>B3xII',typ,code,v&0xffffffff))
 assert call(ui['smp_ui_pop'],ev)==ev
 assert read(ev,1)==(255 if consumed else typ),(code,v,read(ev,1))
def hit(code):
 event(code,1,True);event(code,16,True)
def combo(code):
 event(17,1,False);event(code,3,True)
 event(code,11,True);event(code,18,True);event(17,0,False)
def pos():return int.from_bytes(u.mem_read(ui['seq139']+20,4),'big',signed=True)
assert mode()==0
initial=pat()
combo(52);assert mode()==1
hit(15);hit(14);assert pos()==11
event(9,-1<<24,True,1);assert pos()==10
hit(12);assert mode()==0 and pat()==initial
combo(52);hit(15);hit(10);assert mode()==0 and read(seq+1156,1)==12
combo(54);assert mode()==2
hit(15);hit(14);assert pos()==5
for code,steps,last in [(14,3,8),(11,6,2)]:
 event(code,1,True)
 for i in range(steps-1):event(code,9,True)
 event(code,16,True);assert pos()==last,(code,pos(),last)
hit(12)
event(52,1,False);event(52,16,False);event(54,1,False);event(54,16,False)
assert mode()==0 and read(seq+1156,1)==12
print('PASS smp_ui_pop FUNC+ and FUNC-, held repeats, release, YES, NO, arrows, encoder, unmodified keys')
