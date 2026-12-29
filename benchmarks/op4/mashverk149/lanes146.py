from lab97 import *
print((y/'stage/SHA256SUMS').read_text().strip())
sym=json.loads((y/'cf/hw41/symbols.json').read_text())
src=(y.parent/'insert105/plock_next.py').read_text()
exec(src[src.index('def snd('):src.index('ids=[')])
tab=0x41200000;tmp=0x41210000;back=0x41220000;lst=0x41300100
def save():
 clear(back);u.mem_write(tmp,bytes(26000))
 call(0x400de718,tmp,tab);call(0x400de51e,back,tmp);use(back)
def setlane(t,j,k,n,table=None):
 return call(sym['sl_lock_set'],tab if table is None else table,t,j,k,n)
def getlane(t,j,k):
 return call(sym['sl_lock_get'],back,t,j,k)&65535
