from pathlib import Path
# The preview helper copies only 16 bytes. Stock reference names include 18 characters.
exec(Path('scripts/grid25_test.py').read_text().split('frames=[]')[0].replace('exec(src)',"exec(src.replace('rd(rd(a+12)),16','rd(rd(a+12)),32'))"))
folder=Path('../builds/HW69/checks')
def measure(text):
 u.mem_write(c+32,bytes(1024))
 u.mem_write(0x8006a000,b'%s\0')
 u.mem_write(0x8006a100,text.encode()+b'\0')
 call(0x40115668,c,0x40293c64,64,18,1,0,0,0x8006a000,0x8006a100)
 cols=[i//8 for i,v in enumerate(u.mem_read(c+32,1024)) if v]
 assert cols and min(cols)>0 and max(cols)<127,text
 return max(cols)-min(cols)+1
items={r.split('\t')[-1] for r in (folder/'names.tsv').read_text().splitlines()}
ref=max(measure(s) for s in ('Operator AB Wave','Sample-Rate Redux','Portamento Enabled'))
widths=sorted((measure(s),s) for s in items)
print(ref,widths[-6:])
assert widths[-1][0]<=ref
print('Font width PASS')
