from west_layout import slots,ids
slots,ids=slots[:16],ids[:16]
types=(5,11,12,13,14)
models=[['TOM','TOM','CONG','SUB'],['SNR','CLAP','RIM','CLAV'],['HAT','OPEN','CYM','BELL']]
labels=[('TUNE TYPE DEC BEND TIME '+pair+' NOIS NDEC LP HP CLK CDEC DRV LEV').split() for pair in ['EDGE RAT BODY','EDGE RAT BODY','WID RAT BODY']]
defaults=[[64,0,72,78,40,12,35,15,12,15,92,42,36,22,32,105],[64,0,44,28,30,18,40,58,100,58,100,43,32,18,20,99],[64,0,40,0,29,60,61,72,80,40,112,89,20,19,10,89]]
defaults[0][1]=1
perc_f=['RING','SLAP','WAVE']
perc_g=['DAMP','MUTE','SUB']
labels[0][5]=perc_f[0];labels[0][14]=perc_g[0]
defaults[0][5]=24;defaults[0][14]=20
metal_f=['CHOK','DAMP','BLOM','RING']
labels[2][12:15]=['RAND',metal_f[0],'INHM']
defaults[2][12:15]=[0,24,0]
snare_f=['WIRE','SPRD','RING','DAMP']
labels[1][5]=snare_f[0]
labels[1][14]='SNAP'
defaults[1][5]=40
defaults[1][14]=32
top=[127,3]+[127]*14
models.append(['R','W'])
labels.append('TUNE TYPE STIF NOIS TINE TONE DEC VEL SYM DIST BELL INH DAMP KEY BARK LEV'.split())
defaults.append([64,0,65,21,72,48,82,102,64,42,70,37,78,15,51,100])
models.append(['IMP','SINE','WOOD','PLST'])
labels.append('TUNE WAVE PENV PDEC WDEC HOLD CURV BODY CLICK CTUN CDEC CLEV PNCH TIME BEND BDEC'.split())
defaults.append([64,40,85,42,60,1,29,100,2,75,65,55,76,96,96,86])
def kickraw(i,v):return raw(1,v) if i==8 else round(v*256)
def count(t):return 16
def raw(i,v):return round(v*256) if i!=1 else ((v*127+1)//3)<<8
def epraw(i,v):return (127*v)<<8 if i==1 else raw(i,v)
def header(initial=defaults):
 def arr(n,rows,typ='unsigned short'):
  return 'static const '+typ+' '+n+'[][16]={'+','.join('{'+','.join(map(str,row))+'}' for row in rows)+'};\n'
 import kick52_layout
 return 'static const char *const perc_f[]={"RING","SLAP","WAVE"},*const perc_g[]={"DAMP","MUTE","SUB"};\nstatic const char *const metal_f[]={'+','.join(chr(34)+x+chr(34) for x in metal_f)+'};\nstatic const char *const snare_f[]={'+','.join(chr(34)+x+chr(34) for x in snare_f)+'};\n'+kick52_layout.header()+'static const unsigned short drids[]={'+','.join(map(str,ids))+'};\n'+arr('drdef' ,[[ (kickraw if k==4 else epraw if k==3 else raw)(i,v) for i,v in enumerate(row)] for k,row in enumerate(initial)])+arr('drlabels',[['"'+x+'"' for x in row] for row in labels],'char *const')+arr('drmodels',[['"'+x+'"' for x in row] for row in models],'char *const')
