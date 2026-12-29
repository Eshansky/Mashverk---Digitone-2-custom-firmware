from pathlib import Path
src=Path('scripts/lpg_verify.py').read_text().split("if __name__")[0]
src=src.replace('result=[]','result=[];poke(st,a+8,live.bits(cut/127));poke(st,a+28,1)').replace('.25+(.125 if j%2 else -.125)', '.25 if i==0 and j==0 else 0')
exec(src.split('  result.append')[0]+'  result.extend(x)\n return result')
assert load(Path('../builds/HW43/DN2-HW43-OS1.11.syx').read_bytes()).container.find(7).unpack()==(out/'op4.bin').read_bytes()
import cmath
for res in [0,64,96,112,127]:
 y=run(64,cut=64,res=res,n=12)
 def db(freq):
  return 20*math.log10(abs(sum(v*cmath.exp(-2j*math.pi*freq*i/48000) for i,v in enumerate(y))/sum(y)))
 print(res,round(sum(y)*4,4),max((round(db(i),5),i) for i in range(0,2000,5)),[round(db(i),2) for i in (300,600,750,1200,2400)],flush=True)
