from pathlib import Path
exec(Path(__file__).with_name('enc127.py').read_text().split('def accepted')[0])
for j,i in enumerate(oid):
 rec=0x468fffcc+60*i
 print(j,i,slots[j],*(rd(rec+h) for h in (8,12,16,20)),hex(rd(0x4243325c+68*i+16)))
