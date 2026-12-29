"""Use an automatically booted unit, native SRC setter and real kit address, no hardware."""
from pathlib import Path
exec(Path(__file__).with_name('live133.py').read_text().split('mask=0x405c5600')[0])
ui=json.loads((p/'cf/hw41/symbols.json').read_text())
ev=0x405c5600
def key(n):
 for down in [1,16]:
  u.mem_write(ev,struct.pack('>III',0,n,down))
  assert call(ui['live77_event'],ev,n)==1,(n,down)
for track in [0,6,15]:
 u.mem_write(0x42431a6c,bytes([track]))
 u.mem_write(ui['group138_view'],(track+1).to_bytes(4,'big'))
 sound=kit+52+1163*track
 u.mem_write(sound+222,b'\x13')
 u.mem_write(sound+84,bytes([8,0,0]))
 print('test primary reassignment on',track+1,'initial',hex(read(sound+84,2)))
 key(10);key(26);key(28);key(29);key(10)
 print('new primary and extras',bytes(u.mem_read(sound+84,8)).hex())
 assert read(sound+84,2)==3<<11 and read(sound+86,2)==0x4742 and read(sound+89,1)==16
 key(10);key(28);key(10)
 assert read(sound+84,2)==4<<11 and read(sound+86,1)==0
print('PASS native BUS primary changes after automatic resume, T1/T7/T16')
