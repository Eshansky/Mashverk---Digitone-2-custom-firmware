"""Single source of coefficients and the OLED's steady-state response."""
import math
Q = 1.45
RATE = 48000
def cutoff(k):
    # 1..63 LP, 65..127 HP. 64 is a silent transition of the wet path.
    t = max(0, abs(k-64)-1)/62
    start, stop = (19500,26) if k<64 else (22,15500)
    return start*(stop/start)**t

def coeff(k):
    g=math.tan(math.pi*cutoff(k)/RATE)
    u=1/(1+g*(g+1/Q))
    mix=min(1.,abs(k-64)/6)
    return u,u*g,u*g*g,mix

def response(k,hz):
    s=1j*math.tan(math.pi*hz/RATE)/math.tan(math.pi*cutoff(k)/RATE)
    h=(1 if k<64 else s*s)/(1+s/Q+s*s)
    return 1+coeff(k)[3]*(h-1)

def graphic():
    # 80 log-spaced frequency bins. 0 dB at y=12, 2 dB per pixel.
    data=[]
    for k in range(1,128):
        line=[]
        for i in range(80):
            mag=abs(response(k,20*1000**(i/79)))
            line.append(max(0,min(15,round(12+10*math.log10(max(1.e-6,mag))))))
        data.extend(a|(b<<4) for a,b in zip(line[::2],line[1::2]))
    freqs=[round(cutoff(k)) if k!=64 else 0 for k in range(1,128)]
    return ('static const unsigned char filter_graph[]={' + ','.join(map(str,data)) +
            '};\nstatic const unsigned short filter_hz[]={' + ','.join(map(str,freqs)) + '};\n')
