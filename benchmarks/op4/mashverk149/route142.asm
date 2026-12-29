.SECTION/PM seg_pmco;
.GLOBAL route142.;
route142.:
      R12 = 0x10;
      COMP(R0,R12);
      IF EQ JUMP 0xbf6000;              // string
      IF GT JUMP 0xbf3e10;              // logic
      JUMP 0xbe3700;                    // old
.route142..end:
      .type route142.,STT_FUNC;
