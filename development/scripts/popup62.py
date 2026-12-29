"""Names for the native long-name field, in logical parameter order."""
def row(text):
 return text.split('|')
op=row('Algorithm|Feedback|Feedback Source|Phase Reset|Detune|FM Amount|Envelope Time|Carrier Envelope')
op += [o+' '+s for o in 'ABCD' for s in row('Frequency Mode|Frequency|Fine Tune|Level|Delay|Attack|Decay|End Level')]
op += [o+' '+s for s in ['Waveform','Filter'] for o in 'ABCD']
wave=row('Base Spectrum|Spectrum Center|Spectrum Width|Spectral Tilt|Odd Harmonics|Comb|Spectral Shift|Fundamental|Oscillator Tune|Sync Ratio|Sub Level|Noise Level|Waveform 2|Oscillator Mix|Level 2|Tune 2|Folder Type|Fold Amount|Fold Bias|Symmetry|Feedback|Damping')
chip=row('Pulse 1 Tune|Pulse 1 Duty|Pulse 1 PWM|Pulse 1 Level|Pulse 2 Tune|Pulse 2 Duty|Pulse 2 PWM|Pulse 2 Level|Waveform|Wave Tune|Wave Level|PWM Rate|Register Length|Noise Clock|Noise Decay|Noise Level|Interval 1|Interval 2|Interval 3|Arpeggio Length|Arpeggio Rate|Arpeggio Order|Vibrato Depth|Vibrato Speed|Macro Step 1|Macro Step 2|Macro Step 3|Macro Step 4|Macro Target|Macro Speed|Macro Mode|Macro Depth')
cz=row('Waveform A|Waveform B|Line Select|Modulation Mode|Tune|Interval|Detune|Cross Modulation|Wave Shape A|Wave Shape B|Level A|Level B|Key Follow A|Key Follow B|Sustain Step A|Sustain Step B')
import cz17_layout
cz += [s[0]+' '+('Rate' if s[1]=='R' else 'Level')+' '+s[2] for s in cz17_layout.labels[16:]]
west=row('Tune|Waveform|Symmetry|Fold Amount|Fold Bias|Softness|Folder Mix|Level|Frequency Ratio|Fine Tune|Modulator Wave|Modulator Range|FM Depth|AM Depth|Timbre Depth|Modulator Level|Rise Time|Fall Time|Curve Shape|Curve Mode|Hold Time|Curve Reset|Curve Target|Curve Depth|Random Rate|Slew Time|Random Bias|Random Mode|Random Steps|Clock Link|Random Target|Random Depth')
common=row('Tune|Type|Decay|Pitch Bend|Bend Time|Edge|Frequency Ratio|Body|Noise Level|Noise Decay|Low Pass|High Pass|Click Level|Click Decay|Drive|Level')
perc_f=row('Ring Level|Slap Amount|Waveform')
perc_g=row('Damping|Mute Amount|Sub Level')
snare=row('Snare Wires|Clap Spread|Ring Level|Damping')
metal=row('Choke|Damping|Bloom|Ring Modulation')
drums=[common,common.copy(),common.copy(),
 row('Tune|Piano Type|Hammer Stiffness|Hammer Noise|Tine|Tone Bar|Decay|Velocity|Pickup Symmetry|Pickup Distance|Bell Level|Inharmonicity|Damping|Key Noise|Bark|Level'),
 row('Tune|Waveform|Pitch Envelope|Pitch Decay|Wave Decay|Pitch Hold|Pitch Curve|Body Level|Click Type|Click Tune|Click Decay|Click Level|Punch|Punch Time|Pitch Bend|Bend Decay')]
drums[0][5]=perc_f[0];drums[0][14]=perc_g[0]
drums[1][5]=snare[0];drums[1][14]='Snap'
drums[2][5]='Spread';drums[2][12:15]=['Random Detune',metal[0],'Inharmonicity']
def header():
 tables=dict(oplong=op,wlong=wave,chlong=chip,czlong=cz,sclong=west,drlong=sum(drums,[]),snare_long=snare,metal_long=metal,perc_fl=perc_f,perc_gl=perc_g)
 assert [len(v) for v in tables.values()]==[48,22,32,40,32,80,4,4,3,3]
 assert all(0<len(t)<=16 and t.isascii() for r in tables.values() for t in r)
 return ''.join('static const char *const '+k+'[]={'+','.join('"'+s+'"' for s in r)+'};\n' for k,r in tables.items())
