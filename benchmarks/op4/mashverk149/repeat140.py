from pathlib import Path
exec(Path(__file__).with_name('panels138.py').read_text().split('for k in (6,7,8):')[0])
press(yes)
def hold(code,n):
 assert key(code,1)==1
 for _ in range(n-1):assert key(code,9)==1
 assert key(code,16)==1
hold(up,12)
hold(down,8)
press(yes)
assert ids()==[402,404,405,408,403,407,406,409],ids()
press(yes);hold(up,2);press(yes)
assert ids()==list(range(377,385)),ids()
print('PASS held DOWN to COMP and UP to WAVEFOLD including releases')
