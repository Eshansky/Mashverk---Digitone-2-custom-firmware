"""Two test signals at native rate, fully generated here, and virtual Transfer round-trip."""
from model147 import *
from fault147 import cache
cache()
def make(folder,name,signal):
    file=p/'test-audio'/folder/(name+'.wav')
    file.parent.mkdir(parents=True,exist_ok=True)
    with wave.open(str(file),'wb') as out:
        out.setparams((1,2,48000,0,'NONE','not compressed'))
        out.writeframes(np.rint(signal*(17800/np.max(np.abs(signal)))).astype('<i2').tobytes())
    print(file.name,'SHA256',hashlib.sha256(file.read_bytes()).hexdigest())
    return reader(file)
t=np.arange(14400)/48000
phi=2*np.pi*(420*t+1.8*(1-np.exp(-80*t)))
signal=(np.sin(phi)+.22*np.sin(2.95*phi)*np.exp(-27*t))*np.exp(-19*t)*(1-np.exp(-1800*t))*np.clip((.3-t)*400,0,1)
ping=make('TWIN','MV147 Ping',signal)
ph=2*np.pi*np.arange(2048)/2048
frames=[]
for kind in range(4):
    v=np.zeros_like(ph)
    for i in range(1,32):
        val=[int(i==1), ((-1)**((i-1)//2))*(i%2)/(i*i),1/i,(i%2)/i][kind]
        v+=np.sin(ph*i)*val
    frames.append(v/np.max(np.abs(v)))
shapes=make('CYCLE','MV147 Shapes',np.concatenate(frames))
d=Disk147();g=startup(d);x=new()
send(g,x,'/TWIN/MV147 Ping',ping,False)
send(g,x,'/CYCLE/MV147 Shapes',shapes)
y=new();h=startup(d,y)
for k,title,src in [('TWIN','MV147 Ping',ping),('CYCLE','MV147 Shapes',shapes)]:
 assert items(h,'/'+k)=={title.encode():('F',zlib.crc32(src),len(src))}
 print('PASS',k,title,len(src),hex(zlib.crc32(src)))
em.fetch(h,b'/TWIN/MV147 Ping\0',ping);check(y,0,10000,shapes)
assert y.s.mem.r(e.DIR)==14400
assert all(y.s.mem.r(e.RAM+i*4)==int(np.float32(v/32768).view('<u4')) for i,v in enumerate(np.frombuffer(ping[64:],'>i2')))
print('PASS example PCM on SHARC after restart')
