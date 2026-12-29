"""Archive only the emulator-checked HW143 candidate, without rebuilding it."""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile,ZIP_DEFLATED
from shutil import copyfile
p=Path(__file__).resolve().parent
dest=p.parents[2]/'builds'/'HW143'
syx='DN2-HW143-OS1.11.syx'
img='c80a87ed3d11a2f2ddaee2be0445255677db4d257c94691d73d00999b037d500'
dsp='91638a5da220d9691019ac8427f2f9126df6f5594da87e6668c5bffb80d03ce1'
assert (p/'stage'/syx).stat().st_size==2525856
assert sha256((p/'stage'/syx).read_bytes()).hexdigest()==img
assert sha256((p/'final7.bin').read_bytes()).hexdigest()==dsp
assert (p/'stage/SHA256SUMS').read_text().split()==[img,syx]
guard={'package':[img,'(21/21)','[ok ] signed'],'dsp':['SHARC boot from packed candidate PASS'],
       'automatic':[img,'Task 6 automatic resume followed by 128 complete IRQs PASS','startup packet match 128/128 identical','Task 6 -> 128 IRQ -> 128 SHARC full frames PASS'],
       'fresh142':['PASS native machine change and init wt143f'],'audit142':['352000 limit verified'],
       'grtest143':[img,dsp,'transparent audio'],'grscreen143':['PASS meter poll'],'uigr143':['PASS COMP'],
       'busgr143':['PASS BUS stereo'],'null143':[dsp,'bits 20 samples 73728','bits 21 samples 73728 LOGIC combinations 512'],
       'equivalence143':['LOGIC identical','STRING identical','STRING-5 identical'],
       'full143':[dsp,'no skips'],'test142':[dsp,'62.552 71.116 SKIPS 0','53.578 62.136 SKIPS 0']}
for i in ('cold-128','cold-zero'):guard[i]=[img,'ColdFire table verified 8519 7500','UI boot PASS']
files={syx:p/'stage'/syx,'SHA256SUMS':p/'stage/SHA256SUMS','README-RU.md':p/'HW143-README.md','CHECKS-RU.md':p/'HW143-CHECKS.md'}
for num in (0,5,10,15): files[f'COMP{num}.png']=p/f'COMP{num}.png'
for name in ('STRING','LOGIC','STRING-5'):
 wav=name+'.wav'
 assert (p/wav).read_bytes()==(p.parent/'wt142'/wav).read_bytes()
 files[wav]=p/wav
for name in 'package dsp cold-128 cold-zero automatic fresh142 audit142 test142 stress142 sweep142 mixed142 profile143 spot143 null143 full143 grtest143 grscreen143 uigr143 busgr143 test138 stress138 metercheck drive143 drive_ui143 acidext140 dub143 dubcycle143 stereotest143 uispr143 sprkit143 sprlocks143 spreadcf143 filterstep140 compknobs139 whole142 route142 accel142 kits142 locks142 knobs142 sound142 chord142 equivalence143'.split():
 f=p/(name+'.log')
 s=f.read_text(errors='replace')
 assert s.strip() and 'Traceback' not in s and 'AssertionError' not in s,name
 for word in guard.get(name,[]):assert word in s,(name,word)
 files['checks/'+f.name]=f
for version,log in [('wt142','test142'),('wt142','stack142'),('wt143','drive143'),('wt143','dub143')]:
 f=p.parent/version/(log+'.log')
 assert '6a2a9c19f195e2bdbd6a0f32df9addbcdc14f6a40e35d75916264eb0190dc06b' in f.read_text()
 files['checks/HW142-'+log[:-3]+'.log']=f
assert not dest.exists(),dest
(dest/'checks').mkdir(parents=True)
for name,f in files.items():copyfile(f,dest/name)
archive=dest/'DN2-HW143.zip'
with ZipFile(archive,'w',ZIP_DEFLATED) as z:
 for name in files:z.write(dest/name,arcname='HW143/'+name)
with ZipFile(archive) as z:
 assert z.testzip() is None and len(z.namelist())==len(files)
 assert sha256(z.read('HW143/'+syx)).hexdigest()==img
print('Verified:',len(files),'files,',dest)
