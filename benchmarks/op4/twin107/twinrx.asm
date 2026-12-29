.SECTION/PM seg_pmco;
.GLOBAL twinrx.;
twinrx.:
      R0 = DM(0x268a38);
      R12 = 0x1;
      R0 = R0 AND R12;
      R0 = LSHIFT R0 BY 11;
      R12 = 0x2c1908;
      R0 = R12 + R0;
      DM(0x200bc010) = R0;
      R8 = DM(0x200bc010);
      I1 = R8;
      R0 = DM(0, I1);
      R1 = LSHIFT R0 BY -8;
      R12 = 0xa56a71;
      COMP(R1, R12);
      IF NE JUMP 0xbdd0b1;                   // -> wr_twinrx_else_2.
      R8 = DM(0x200bc010);
      R12 = 0x200bc400;
      I2 = R12;
      R15 = 0xffff;
      R14 = 0xa5;
      R13 = 0xff;
      R10 = 0x40;
      R11 = 0x0;
      R9 = 0x1d0f;
      R7 = 0x20;
.GLOBAL wr_twinrx_loop_3.;
wr_twinrx_loop_3.:
      I1 = R8;
      R1 = DM(0, I1);
      R2 = LSHIFT R1 BY -24;
      R1 = LSHIFT R1 BY -8;
      R2 = R2 - R14;
      R11 = R11 OR R2;
      R1 = R1 AND R15;
      R9 = R9 + R1;
      DM(I2, M6) = F1;
      R1 = DM(1, I1);
      R2 = LSHIFT R1 BY -24;
      R1 = LSHIFT R1 BY -8;
      R2 = R2 - R14;
      R11 = R11 OR R2;
      R1 = R1 AND R15;
      R9 = R9 + R1;
      DM(I2, M6) = F1;
      R1 = DM(2, I1);
      R2 = LSHIFT R1 BY -24;
      R1 = LSHIFT R1 BY -8;
      R2 = R2 - R14;
      R11 = R11 OR R2;
      R1 = R1 AND R15;
      R9 = R9 + R1;
      DM(I2, M6) = F1;
      R1 = DM(3, I1);
      R2 = LSHIFT R1 BY -24;
      R1 = LSHIFT R1 BY -8;
      R2 = R2 - R14;
      R11 = R11 OR R2;
      R1 = R1 AND R15;
      R9 = R9 + R1;
      DM(I2, M6) = F1;
      R1 = DM(4, I1);
      R2 = LSHIFT R1 BY -24;
      R1 = LSHIFT R1 BY -8;
      R2 = R2 - R14;
      R11 = R11 OR R2;
      R1 = R1 AND R15;
      R9 = R9 + R1;
      DM(I2, M6) = F1;
      R1 = DM(5, I1);
      R2 = LSHIFT R1 BY -24;
      R1 = LSHIFT R1 BY -8;
      R2 = R2 - R14;
      R11 = R11 OR R2;
      R1 = R1 AND R15;
      R9 = R9 + R1;
      DM(I2, M6) = F1;
      R1 = DM(6, I1);
      R2 = LSHIFT R1 BY -24;
      R1 = LSHIFT R1 BY -8;
      R2 = R2 - R14;
      R11 = R11 OR R2;
      R1 = R1 AND R15;
      R9 = R9 + R1;
      DM(I2, M6) = F1;
      R1 = DM(7, I1);
      R2 = LSHIFT R1 BY -24;
      R1 = LSHIFT R1 BY -8;
      R2 = R2 - R14;
      R11 = R11 OR R2;
      R1 = R1 AND R15;
      R9 = R9 + R1;
      DM(I2, M6) = F1;
      R8 = R8 + R10;
      R7 = R7 - 1;
      IF NE JUMP 0xbdd039;                   // -> wr_twinrx_loop_3.
      DM(0x200bc014) = R9;
      DM(0x200bc018) = R11;
      JUMP 0xbdd138;                         // -> wr_twinrx_fi_4.
.GLOBAL wr_twinrx_else_2.;
wr_twinrx_else_2.:
      R12 = 0xffffff;
      R0 = R0 AND R12;
      R12 = 0xa56a71;
      COMP(R0, R12);
      IF NE JUMP 0xbdd1e8;                   // -> wr_twinrx_done_1.
      R8 = DM(0x200bc010);
      R12 = 0x200bc400;
      I2 = R12;
      R15 = 0xffff;
      R14 = 0xa5;
      R13 = 0xff;
      R10 = 0x40;
      R11 = 0x0;
      R9 = 0x1d0f;
      R7 = 0x20;
.GLOBAL wr_twinrx_loop_5.;
wr_twinrx_loop_5.:
      I1 = R8;
      R1 = DM(0, I1);
      R2 = LSHIFT R1 BY -16;
      R2 = R2 AND R13;
      R2 = R2 - R14;
      R11 = R11 OR R2;
      R1 = R1 AND R15;
      R9 = R9 + R1;
      DM(I2, M6) = F1;
      R1 = DM(1, I1);
      R2 = LSHIFT R1 BY -16;
      R2 = R2 AND R13;
      R2 = R2 - R14;
      R11 = R11 OR R2;
      R1 = R1 AND R15;
      R9 = R9 + R1;
      DM(I2, M6) = F1;
      R1 = DM(2, I1);
      R2 = LSHIFT R1 BY -16;
      R2 = R2 AND R13;
      R2 = R2 - R14;
      R11 = R11 OR R2;
      R1 = R1 AND R15;
      R9 = R9 + R1;
      DM(I2, M6) = F1;
      R1 = DM(3, I1);
      R2 = LSHIFT R1 BY -16;
      R2 = R2 AND R13;
      R2 = R2 - R14;
      R11 = R11 OR R2;
      R1 = R1 AND R15;
      R9 = R9 + R1;
      DM(I2, M6) = F1;
      R1 = DM(4, I1);
      R2 = LSHIFT R1 BY -16;
      R2 = R2 AND R13;
      R2 = R2 - R14;
      R11 = R11 OR R2;
      R1 = R1 AND R15;
      R9 = R9 + R1;
      DM(I2, M6) = F1;
      R1 = DM(5, I1);
      R2 = LSHIFT R1 BY -16;
      R2 = R2 AND R13;
      R2 = R2 - R14;
      R11 = R11 OR R2;
      R1 = R1 AND R15;
      R9 = R9 + R1;
      DM(I2, M6) = F1;
      R1 = DM(6, I1);
      R2 = LSHIFT R1 BY -16;
      R2 = R2 AND R13;
      R2 = R2 - R14;
      R11 = R11 OR R2;
      R1 = R1 AND R15;
      R9 = R9 + R1;
      DM(I2, M6) = F1;
      R1 = DM(7, I1);
      R2 = LSHIFT R1 BY -16;
      R2 = R2 AND R13;
      R2 = R2 - R14;
      R11 = R11 OR R2;
      R1 = R1 AND R15;
      R9 = R9 + R1;
      DM(I2, M6) = F1;
      R8 = R8 + R10;
      R7 = R7 - 1;
      IF NE JUMP 0xbdd0d3;                   // -> wr_twinrx_loop_5.
      DM(0x200bc014) = R9;
      DM(0x200bc018) = R11;
.GLOBAL wr_twinrx_fi_4.;
wr_twinrx_fi_4.:
      R12 = 0x0;
      COMP(R11, R12);
      IF NE JUMP 0xbdd1e8;                   // -> wr_twinrx_done_1.
      R4 = DM(0x200bc7fc);
      R4 = LSHIFT R4 BY 1;
      R9 = R9 - R4;
      R9 = LSHIFT R9 BY 16;
      COMP(R9, R12);
      IF NE JUMP 0xbdd1e8;                   // -> wr_twinrx_done_1.
      R4 = DM(0x200bc404);
      R8 = DM(0x200bc000);
      R8 = R8 + 1;
      COMP(R4, R8);
      IF NE JUMP 0xbdd1e8;                   // -> wr_twinrx_done_1.
      R9 = DM(0x200bc408);
      R8 = DM(0x200bc004);
      COMP(R9, R8);
      IF NE JUMP 0xbdd1e8;                   // -> wr_twinrx_done_1.
      R12 = 0x40;
      COMP(R9, R12);
      IF GE JUMP 0xbdd1e8;                   // -> wr_twinrx_done_1.
      R0 = DM(0x200bc40c);
      R10 = DM(0x200bc410);
      R10 = LSHIFT R10 BY 16;
      R10 = R10 OR R0;
      R0 = DM(0x200bc414);
      R11 = DM(0x200bc418);
      R11 = LSHIFT R11 BY 16;
      R11 = R11 OR R0;
      R12 = 0x3a980;
      COMP(R10, R12);
      IF GT JUMP 0xbdd1e8;                   // -> wr_twinrx_done_1.
      R12 = 0x0;
      COMP(R10, R12);
      IF LE JUMP 0xbdd1e8;                   // -> wr_twinrx_done_1.
      R8 = DM(0x200bc008);
      COMP(R11, R8);
      IF NE JUMP 0xbdd1e8;                   // -> wr_twinrx_done_1.
      COMP(R11, R10);
      IF GE JUMP 0xbdd1e8;                   // -> wr_twinrx_done_1.
      R11 = PASS R11;
      IF EQ JUMP 0xbdd1a1;                   // -> wr_twinrx_else_6.
      R8 = DM(0x200bc00c);
      COMP(R8, R10);
      IF NE JUMP 0xbdd1e8;                   // -> wr_twinrx_done_1.
      JUMP 0xbdd1a4;                         // -> wr_twinrx_fi_7.
.GLOBAL wr_twinrx_else_6.;
wr_twinrx_else_6.:
      DM(0x200bc00c) = R10;
.GLOBAL wr_twinrx_fi_7.;
wr_twinrx_fi_7.:
      R8 = LSHIFT R9 BY 20;
      R12 = -0x7a000000;
      R8 = R8 + R12;
      R0 = LSHIFT R11 BY 2;
      R8 = R8 + R0;
      I1 = R8;
      R8 = 0x200bc41c;
      I2 = R8;
      R7 = R10 - R11;
      R12 = 0xf8;
      R7 = MIN(R7, R12);
      R11 = R11 + R7;
      R13 = -0x1f;
.GLOBAL wr_twinrx_loop_8.;
wr_twinrx_loop_8.:
      R0 = DM(I2, M6);
      R0 = LSHIFT R0 BY 16;
      F0 = FLOAT R0 BY R13;
      DM(I1, M6) = F0;
      R7 = R7 - 1;
      IF NE JUMP 0xbdd1bf;                   // -> wr_twinrx_loop_8.
      COMP(R11, R10);
      IF NE JUMP 0xbdd1df;                   // -> wr_twinrx_else_9.
      R8 = LSHIFT R9 BY 2;
      R12 = 0x200bc100;
      R8 = R8 + R12;
      I1 = R8;
      DM(0, I1) = R10;
      R9 = R9 + 1;
      DM(0x200bc004) = R9;
      R11 = 0x0;
.GLOBAL wr_twinrx_else_9.;
wr_twinrx_else_9.:
      DM(0x200bc008) = R11;
      R8 = DM(0x200bc404);
      DM(0x200bc000) = R8;
.GLOBAL wr_twinrx_done_1.;
wr_twinrx_done_1.:
      JUMP 0xbd8003;                    // meter
.twinrx..end:
      .type twinrx.,STT_FUNC;
