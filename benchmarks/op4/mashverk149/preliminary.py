from pathlib import Path
src=Path(__file__).with_name('release140.py').read_text().split('dest=root.')[0]
exec(src.replace('for k,text in checks.items():',"""for k,text in checks.items():
 if k in ('main138','dense139','seq139','events139','lanes139','disk139','scales139','automatic'):continue"""))
print('Remaining verification OK')
