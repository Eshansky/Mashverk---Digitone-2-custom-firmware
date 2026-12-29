"""Ten complete frames at ANLG 127. Covers the next eight-word commit."""
from release97 import *
import sys
s=(TEST/'measure104.py').read_text().replace('([0,127] if n==16 else [0])','[127]')
s=s.replace("exec(compile(s,'cost105.py','exec'))","""assert 'b in range(3)' in s and 'waves(64*4' in s
s=s.replace('b in range(3)','b in range(10)').replace('waves(64*4','waves(64*10')
exec(compile(s,'cost105.py','exec'))""")
sys.argv=['packet','16','2']
exec(compile(s,'packet','exec'))
