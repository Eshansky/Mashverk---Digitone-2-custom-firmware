.SECTION/PM seg_pmco;
.GLOBAL side.;
side.:
      R0 = DM(0x200e9f00);
      DM(0x200e9f04) = R0;
      R0 = 0x0;
      DM(0x200e9f00) = R0;
      R0 = DM(0x200e9f08);
      DM(0x200e9f0c) = R0;
      R0 = 0x0;
      DM(0x200e9f08) = R0;
      DM(0x200e9f90) = R0;
      R0 = DM(0x200e9680);
      R0 = PASS R0;
      IF EQ JUMP 0xbf4c23;                   // -> wr_side_else_1.
      JUMP 0xbf4d00;                    // stereo spread
.GLOBAL wr_side_else_1.;
wr_side_else_1.:
      I5 = 0x002578b8;
      JUMP 0x1c1f9f;                    // resume
.side..end:
      .type side.,STT_FUNC;
