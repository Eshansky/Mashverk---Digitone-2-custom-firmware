from pathlib import Path
s=Path(__file__).with_name('sweep140.py').read_text()
exec(s.replace('[0,1,2,3,*range(5,19)]','range(5,15)').replace('for d in (0,1):','for d in (0,):').replace('range(64)','range(128)').replace('patch82(t,b*3+j)','patch82(t,b*4+j)').replace('j%5==0','j%2==0'))
