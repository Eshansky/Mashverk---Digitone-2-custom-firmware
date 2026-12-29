from pathlib import Path
src=Path(__file__).with_name('scan115.py').read_text().split("u.mem_write(0x80004000")[0]
src=src.replace('range(350,377)','range(350,393)').replace('range(120,128))*3','range(120,128))*5')
src=src.replace('def expected(m,k):','fx_ids.extend([list(range(369,377)),[],list(range(377,385)),[385,386,387,388,390,391,392]])\ndef expected(m,k):')
src=src.replace('for mode in range(4):','for mode in [6,7,5,0,1,2,3,4]:').replace('range(5,15)','range(5,18)').replace('for f in range(8):','for f in [8,9,10,0,1,2,3,4,5,6,7]:')
src=src.replace('    extra=[','''    if f>=8:
     expected_filter=set(range(393+(f-8)*3,396+(f-8)*3))
     assert expected_filter<=set(dest),(f,k,expected_filter,dest)
    extra=[''')
exec(src)
