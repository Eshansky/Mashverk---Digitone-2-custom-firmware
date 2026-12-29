from pathlib import Path
exec((Path(__file__).parent/'ui.py').read_text().split("show('pg');press(yes)")[0])
assert row(snd)[13]==8192 and ids()==[0]*8
show('bypass')
press(yes);show('menu');press(no);assert row(snd)==baseline
for k,m in enumerate([0,1,2,3,4,5]):
 press(yes if k==0 else right)
 for j in range(6):press(up)
 for j in range((k+1)%6):press(down)
 press(yes)
 print('Select',k,row(snd),ids())
 assert row(snd)[13]==[0,0xb053,0x4000,0x7000,0x5000,8192][k] or (m in (2,3,4) and row(snd)[13]&0xf000==[0,0,0x4000,0x7000,0x5000][k])
 show('ins%d'%k)
 if not k:press(yes);show('editor');press(no)
assert ids()==[0]*8
print('Fresh FX2 BYPASS, cancel, select all 5 inserts and return to bypass PASS')
