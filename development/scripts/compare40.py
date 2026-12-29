from pathlib import Path
import zlib
def read(n):
 a=Path('../builds/HW%d/checks/all.png'%n).read_bytes()
 p=a.index(b'IDAT')
 data=zlib.decompress(a[p+4:p+4+int.from_bytes(a[p-4:p],'big')])
 assert len(data)==1057*580
 return [b''.join(data[y*1057+1+i%4*264:y*1057+1+(i%4+1)*264] for y in range(i//4*116,i//4*116+116)) for i in range(20)]
a,b=read(39),read(40)
assert [i for i in range(20) if a[i]==b[i]]==[0,1,2,3,4,5,11,12]
print('unchanged 8 pages')
