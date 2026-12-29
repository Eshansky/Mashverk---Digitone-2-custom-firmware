# tenths of a Hz, 63 steps on each side + centre. Wide range multiplies by ten.
steps=([0]+list(range(1,11))+list(range(12,31,2))+list(range(35,101,5))
        +list(range(110,201,10))+list(range(225,401,25))+list(range(450,701,50))+[800,900,1000,1250,1500])
assert len(steps)==64,len(steps)
def freq(x):
 n=(x&127)-63
 return (-1 if n<0 else 1)*steps[min(abs(n),63)]*(1 if x&128 else .1)
