from pathlib import Path
import csv,xml.etree.ElementTree as et
p=Path(__file__).resolve().parent
records=list(csv.DictReader((p/'follower136.csv').open()))
data=[(float(r['ms']),float(r['detector_source']),float(r['amp_vol'])) for r in records]
assert len(data)==620 and min(d[2]for d in data)>70
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 494" width="1000" height="494" role="img" aria-labelledby="title"><title id="title">Измеренное изменение громкости CYCLE при двух ударах KICK</title><rect width="1000" height="494" fill="white"/><g font-family="Helvetica Neue,Arial,sans-serif" fill="#121212">']
def text(x,y,t,size=16,anchor='start',weight=400):
 out.append(f'<text x="{x:.1f}" y="{y}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}">{t}</text>')
def line(x,y,r,z,c='#bbb',u=1,dash='none'):
 out.append(f'<line x1="{x}" y1="{y}" x2="{r}" y2="{z}" stroke="{c}" stroke-width="{u}" stroke-dasharray="{dash}"/>')
def X(t):return 84+878*t/413
def Y(a):return 208-112*a/maxk
def V(a):return 398-114*(a-70)/30
maxk=max(d[1] for d in data)
text(32,39,'ENVELOPE FOLLOWER',23,weight=700)
text(962,39,'HW143    /    48 кГц    /    32 отсчёта',16,'end')
line(32,52,962,52,'black',2)
text(84,82,'T1   KICK    /    Пик входного сигнала относительно максимума',17,weight=700)
text(84,270,'T2   CYCLE    /    Значение AMP VOL',17,weight=700)
for t in range(0,401,50):
 x=X(t)
 line(x,96,x,208,'#eaeaea');line(x,284,x,398,'#eaeaea')
 text(x,422,str(t),15,'middle')
for n in [0,50,100]:
 y=Y(maxk*n/100)
 text(74,y+5,str(n)+'%',14,'end');line(84,y,962,y,'#ccc')
for n in [100,90,80,70]:
 y=V(n)
 text(74,y+5,str(n),14,'end');line(84,y,962,y,'#ccc')
for j in [50,410]:
 x=X(j*2/3)
 line(x,96,x,208,'#777',1.5,'4 4');line(x,284,x,398,'#777',1.5,'4 4')
for k,m,width in [(1,Y,1.7),(2,V,2.9)]:
 points=' '.join(f'{X(a[0]):.2f},{m(a[k]):.2f}' for a in data)
 out.append(f'<polyline points="{points}" stroke="#111" fill="none" stroke-width="{width}" stroke-linejoin="round"/>')
for i,j in [(50,200),(410,560)]:
 t,k,a=min(data[i:j],key=lambda d:d[2])
 out.append(f'<circle cx="{X(t)}" cy="{V(a)}" r="4"/>')
 text(X(t)+44,389,('%.1f'%a).replace('.',','),15,weight=700)
line(32,440,962,440,'black',1)
text(32,471,'ATK 2      HOLD 4      SENS 120      REL 24      RSET OFF      DEP −56',16,weight=500)
text(962,471,'Время, мс',16,'end')
out.append('</g></svg>')
s='\n'.join(out)
et.fromstring(s)
(p/'follower137.svg').write_text(s)
