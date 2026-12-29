"""Dry SYN defaults used only on a machine change. Values use each layout's
logical parameter order. Keep the older test sounds as modulation fixtures."""
# OP-4: A at 1:1, silent modulation paths. B is ready at 2:1 on raising AMT.
OP4 = [0,0,1,0,64,0,64,2]
for ratio,level in [(1,90),(2,64),(1,0),(1,0)]:
    OP4 += [0,ratio*4-1,64,level,0,0,0,127]
OP4 += [0]*4 + [64]*4

# CZ: one saw, constant DCW. Only the first point is held. All six levels
# agree so releasing a key cannot sweep the spectrum.
cz_static = [99,99,99,99, 99,99,99,99]
CZ = [0,0,0,0,24,36,60,0, 40,0,100,0,0,0,1,1] + cz_static*2 + [99]*8
INIT = {
    # TOM. Just the root and a little of the second mode.
    5: [64,1,62,0,0,0,32,14, 0,0,127,0,0,0,0,100],
    6: OP4,
    # WAVE. Pure fundamental, dry folder, OSC2 at unity but mixed out.
    7: [0,54,100,64,64,0,64,100, 64,0,0,0,0,0,64,64, 0,0,64,64,0,0],
    # CHIP. One 50% pulse. LEN 1, all intervals at unison, macro depth off.
    8: [64,127,0,94,64,127,0,0, 0,64,0,0,1,0,0,0,
        64,64,64,0,0,0,0,0, 0,0,0,0,0,2,0,0],
    9: CZ,
    # WEST. One dry triangle, no FM/AM/TIM. MIX ready for FLD.
    10:[64,1,64,0,64,0,127,80, 3,64,0,0,0,0,0,0,
        0,0,64,0,0,1,0,64, 0,0,64,0,0,0,0,64],
    # SNR. Dry membrane and short band-limited noise. No click or snap.
    11:[64,0,42,0,0,0,32,38, 84,50,106,38,0,0,0,96],
    # HAT. Fixed partials and a short noise tail.
    12:[64,0,36,0,0,53,60,60, 58,35,112,83,0,0,0,88],
    # EP-73. R, fixed hammer, no key noise, bark or velocity modulation.
    13:[64,0,55,0,80,38,84,0, 64,40,26,0,72,0,0,100],
    # KICK. Sine plus one short pitch drop. No click, punch or second bend.
    14:[64,0,58,66,0,0,36,100, 0,64,0,0,0,0,64,0],
}
assert {k:len(v) for k,v in INIT.items()} == {5:16,6:48,7:22,8:32,9:40,10:32,11:16,12:16,13:16,14:16}

