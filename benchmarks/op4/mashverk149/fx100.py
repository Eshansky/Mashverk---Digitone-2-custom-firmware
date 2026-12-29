# Public names, upper limit, init, per-page UI label.
fx=[
 ('Tape',[
 ('Wow','WOW',127,22),('Flutter','FLUT',127,16),('Tape Age','AGE',127,32),('Tape Saturation','SAT',127,54),
 ('Head Bump','BUMP',127,23),('Tape Wear','WEAR',127,5),('Tape Bias','BIAS',127,64),('Tape Mix','MIX',127,96)]),
 ('Reverse',[
 ('Delay Time','TIME',127,88),('Delay Feedback','FDBK',127,45),('Delay Speed','SPD',127,64),('Delay Fade','FADE',127,32),
 ('Delay Sync','SYNC',1,1),('Reverse Play','REV',1,1),('Feedback Tone','TONE',127,80),('Delay Mix','MIX',127,76)])]
fx.append(('Disperser',[
 ('Focus A','FRQ1',127,43),('Bandwidth A','BW1',127,56),('Stages A','STG1',127,127),('Blend A','BLD1',127,127),
 ('Focus B','FRQ2',127,73),('Bandwidth B','BW2',127,65),('Stages B','STG2',127,85),('Disperser Mix','MIX',127,127)]))
sync=['1/128','1/64','1/32T','1/32','1/16T','1/16','1/8T','1/8','1/8.','1/4T','1/4','1/4.']
# ascending quarter fractions: dotted eighth is longer than quarter triplet
sync[8:10]=['1/4T','1/8.']
fx.extend([
 ('Wavefold',[
 ('Folding Amount','FOLD',127,62),('Symmetry','SYM',127,64),('Round Corners','SOFT',127,54),('Output Tone','TONE',127,105),
 ('Input Highpass','HP',127,0),('Envelope Amount','ENV',127,64),('Envelope Decay','DEC',127,45),('Wavefold Mix','MIX',127,76)]),
 ('Dub Echo',[
 ('Echo Time','TIME',127,88),('Echo Feedback','FDBK',127,73),('Feedback Highpass','HP',127,39),('Feedback Lowpass','LP',127,93),
 ('Tempo Sync','SYNC',1,1),('Feedback Saturation','SAT',127,52),('Echo Ducking','DUCK',127,22),('Echo Mix','MIX',127,48)])])
fx.append(('Compressor',[
 ('Threshold','THR',127,79),('Ratio','RAT',127,64),('Attack','ATK',127,80),('Release','REL',127,64),
 ('Sidechain HP','SCF',127,0),('Max Reduction','RNG',127,64),('Makeup Gain','GAIN',127,14),('Compressor Mix','MIX',127,127)]))
filters=[
 [('Vowel Morph','MORF',67,46),('Formant Size','SIZE',66,64),('Formant Resonance','RES',68,70)],
 [('Peak Frequency','FREQ',67,56),('Peak Interval','INT',66,37),('Peak Resonance','RES',68,80)],
 [('Acid Cutoff','FREQ',67,72),('Acid Resonance','RES',68,86),('Ladder Drive','DRV',66,44)]]
def strings():
 s=''
 for j,(name,par) in enumerate(fx):
  s+='static const struct {u32 len,cap,refs;char text[12];} tit%d={%d,%d,0xffffffff,"%s"};\n'%(j,len(name),len(name),name)
 s+='const u32 record100[6][11]={'+','.join('{(u32)tit%d.text,(u32)tit%d.text,'%(j,j)+','.join(str(402+[0,2,3,6,1,5,4,7][k] if j==5 else 353+8*j+k)for k in range(8))+',10}' for j in range(len(fx)))+'};\n'
 s+='static const char *const labels100[]={'+','.join('"'+r[1]+'"' for _,par in fx for r in par)+'};\n'
 s+='static const char *const division100[]={'+','.join('"'+v+'"' for v in sync)+'};\n'
 return s
def defs():
 return 'static const u8 init100[6][9]={'+','.join('{'+','.join(str(v)for _,_,_,v in par)+'}'for _,par in fx)+'};\n'
