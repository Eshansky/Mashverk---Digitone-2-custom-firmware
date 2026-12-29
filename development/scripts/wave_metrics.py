from pathlib import Path
import numpy as np,json,sys
def sample(row,mix,n=1024):
 x=np.interp(np.arange(n)*32/n,np.arange(33),row+[row[0]])
 y=x*(1+10*(20/127)**2)
 return x+(1-np.abs((y+1)%4-2)-x)*mix/127
def dist(x):
 p=np.abs(np.fft.rfft(x))[:,1:]
 p/=np.linalg.norm(p,axis=1,keepdims=True)
 return (np.arccos(np.clip(np.sum(p[1:]*p[:-1],axis=1),0,1))*180/np.pi).round(1)
if __name__=='__main__':
 for key in sys.argv[1:]:
  a=Path('../benchmarks/op4')/key
  rows=json.loads((a/'sweep.json').read_text())
  for j,name in enumerate('BASE CNTR WDTH TILT STRC COMB EDGE FUND'.split()):
   print(name,*[dist([sample(rows[f'0-{j}-{v}'],mix) for v in [0,32,64,96,127]]) for mix in [0,80]])
