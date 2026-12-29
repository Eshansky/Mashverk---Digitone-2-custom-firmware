from pathlib import Path
f=Path(__file__).parent
p=f.parent/'wt135'
exec((p/'live133.py').read_text().replace('p=Path(__file__).parent','').split('mask=')[0])
print('kit header',bytes(u.mem_read(kit,52)).hex())
for t in range(4):print('track',t,bytes(u.mem_read(kit+52+t*1163,24)).hex(),bytes(u.mem_read(kit+52+t*1163+220,7)).hex())
print('levels',bytes(u.mem_read(0x80005e60+116,32)).hex())
print('header',bytes(u.mem_read(0x80005e60,54)).hex())
for t in [0,6,18,19]:print(t,[call(0x400dc02a,k,t,0)for k in (32,43,67,89,90)])
