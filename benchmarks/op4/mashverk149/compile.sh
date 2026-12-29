#!/bin/bash
set -eo pipefail
cd "$(dirname "$0")"
ui_poll=$(python3 -c 'import json;pc=json.load(open("cf/hw41/symbols.json"))["wr_poll"];assert 0x46ac0000<=pc<0x46af0000 and not pc%2;print(hex(pc)+"u")')
compile_receiver(){
 (
 cd "$1"
 m68k-elf-gcc -DUI_POLL134="$ui_poll" -mcpu=5475 -Os -std=c11 -Wall -Wextra -Werror -Wno-unused-function -ffreestanding -fno-builtin -fno-jump-tables -fstack-usage -c twin.c -o twin.o
 m68k-elf-ld -T twin.ld twin.o -o twin.elf
 m68k-elf-size twin.elf
 m68k-elf-objcopy -O binary twin.elf twin.bin
 m68k-elf-nm -n twin.elf > symbols
 m68k-elf-objdump -d twin.elf > twin.dis
 )
}

compile_receiver .
python3 - <<'PY'
import json
from pathlib import Path
s={r[2]:int(r[0],16) for row in Path('symbols').read_text().splitlines() if len((r:=row.split()))==3}
assert s['twin_tdm']==0x46860000 and s['wt']==0x468a0000 and s['_end']<0x468f0000
assert s["previews"]==0x468d3000 and s["_end"]==0x468eb000
b=Path('twin.bin').read_bytes()
assert not any(t.to_bytes(4,'big') in b for t in (0x4012c4b2,0x4012c360))
assert b.count(bytes.fromhex('4012c780'))==2
assert b.count(bytes.fromhex('4012c59a'))>=1
assert s['ready109']==0x46872ee4 and s['shown109']==0x46872fe4
old=json.loads(Path('../wt128/symbols.json').read_text())
for k in ['bank','rev109','shown109','ready109','ready_count','phase','mutating','wt','cy','twin_tdm']:
 assert s[k]==old[k],(k,hex(s[k]),hex(old[k]))
Path('symbols.json').write_text(json.dumps(s,indent=2))
PY
