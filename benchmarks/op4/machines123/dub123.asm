.SECTION/PM seg_pmco;
.GLOBAL dub123.;
dub123.:
      R1 = DM(11, I2);
      R0 = DM(15, I2);
      R0 = LSHIFT R0 BY 7;
      R1 = R0 OR R1;
      R1 = LSHIFT R1 BY 2;
      R12 = 0x30;
      R1 = MAX(R1, R12);
      DM(31, I2) = R1;
      R0 = DM(24, I2);
      R0 = PASS R0;
      IF NE JUMP 0xbcea1a;                   // -> wr_dub123_else_1.
      DM(24, I2) = R1;
.GLOBAL wr_dub123_else_1.;
wr_dub123_else_1.:
      R1 = DM(12, I2);
      R12 = 0x0;
      F1 = FLOAT R1 BY R12;
      R12 = 0x3bf8fc36;                 // 0.0075984252616763115
      F1 = F1 * F12;
      DM(32, I2) = R1;
      R0 = DM(13, I2);
      R0 = LSHIFT R0 BY 4;
      R12 = 0x2009e400;
      R0 = R12 + R0;
      I1 = R0;
      R1 = DM(0, I1);
      DM(33, I2) = R1;
      R0 = DM(14, I2);
      R0 = LSHIFT R0 BY 4;
      R0 = R12 + R0;
      I1 = R0;
      R1 = DM(1, I1);
      DM(34, I2) = R1;
      R1 = DM(16, I2);
      R12 = 0x0;
      F1 = FLOAT R1 BY R12;
      R12 = 0x3d214285;                 // 0.03937007859349251
      F1 = F1 * F12;
      DM(35, I2) = R1;
      R1 = DM(17, I2);
      R12 = 0x0;
      F1 = FLOAT R1 BY R12;
      R12 = 0x3d214285;                 // 0.03937007859349251
      F1 = F1 * F12;
      DM(36, I2) = R1;
      R8 = DM(19, I2);
      R10 = DM(22, I2);
      R11 = DM(23, I2);
      R13 = DM(25, I2);
      R14 = DM(26, I2);
      R15 = DM(27, I2);
      R6 = 0x0;                         // 0.0
      R0 = DM(24, I2);
      R1 = DM(31, I2);
      R9 = 0x20;
.GLOBAL wr_dub123_loop_2.;
wr_dub123_loop_2.:
      R5 = DM(I4,M6);
      R12 = 0x7f800000;
      R0 = R5 AND R12;
      COMP(R0,R12);
      IF EQ R5 = R5 - R5;
      R12 = -0x3f800000;                // -4.0
      F5 = MAX(F5, F12);
      R12 = 0x40800000;                 // 4.0
      F5 = MIN(F5, F12);
      R0 = DM(31, I2);
      R1 = 0x0;
      COMP(R11, R0);
      IF LT JUMP 0xbcea9c;                   // -> wr_dub123_else_3.
      R0 = R10 - R0;
      R12 = 0xffff;
      R0 = R0 AND R12;
      R0 = LSHIFT R0 BY 2;
      R12 = DM(30, I2);
      R0 = R12 + R0;
      I1 = R0;
      R1 = DM(0, I1);
.GLOBAL wr_dub123_else_3.;
wr_dub123_else_3.:
      R0 = DM(24, I2);
      R3 = DM(31, I2);
      COMP(R0, R3);
      IF EQ JUMP 0xbceac0;                   // -> wr_dub123_else_4.
      R0 = DM(24, I2);
      R2 = 0x0;
      COMP(R11, R0);
      IF LT JUMP 0xbceabd;                   // -> wr_dub123_else_5.
      R0 = R10 - R0;
      R12 = 0xffff;
      R0 = R0 AND R12;
      R0 = LSHIFT R0 BY 2;
      R12 = DM(30, I2);
      R0 = R12 + R0;
      I1 = R0;
      R2 = DM(0, I1);
.GLOBAL wr_dub123_else_5.;
wr_dub123_else_5.:
      F1 = F1 - F2;
      F1 = F1 * F6;
      F1 = F1 + F2;
.GLOBAL wr_dub123_else_4.;
wr_dub123_else_4.:
      R12 = 0x3d000000;                 // 0.03125
      F6 = F6 + F12;
      F1 = F1 - F13;
      R2 = DM(33, I2);
      F2 = F1 * F2;
      F13 = F13 + F2;
      F1 = F1 - F14;
      R2 = DM(34, I2);
      F1 = F1 * F2;
      F14 = F14 + F1;
      R12 = 0x0;                        // 0.0
      F2 = F12 - F14;
      F2 = MAX(F2, F14);
      R3 = DM(35, I2);
      F2 = F2 * F3;
      R12 = 0x3f800000;                 // 1.0
      F2 = F2 + F12;
      F3 = RECIPS F2;
      F2 = F2 * F3;
      R12 = 0x40000000;                 // 2.0
      F2 = F12 - F2;
      F3 = F3 * F2;
      F1 = F14 * F3;
      R3 = DM(32, I2);
      F3 = F1 * F3;
      F3 = F3 + F5;
      R12 = -0x3fc00000;                // -3.0
      F3 = MAX(F3, F12);
      R12 = 0x40400000;                 // 3.0
      F3 = MIN(F3, F12);
      R12 = DM(30, I2);
      R0 = LSHIFT R10 BY 2;
      R0 = R12 + R0;
      I1 = R0;
      DM(0, I1) = R3;
      R10 = R10 + 1;
      R12 = 0xffff;
      R10 = R10 AND R12;
      R11 = R11 + 1;
      R12 = 0x10000;
      R11 = MIN(R11, R12);
      R12 = 0x0;                        // 0.0
      F2 = F12 - F5;
      F2 = MAX(F2, F5);
      R12 = 0x3f7fee4e;                 // 0.9997299909591675
      F15 = F15 * F12;
      F15 = MAX(F15, F2);
      R3 = DM(36, I2);
      F3 = F3 * F15;
      R12 = 0x3f800000;                 // 1.0
      F3 = F3 + F12;
      F2 = RECIPS F3;
      F1 = F1 * F2;
      R7 = DM(21, I2);
      F8 = F8 + F7;
      R7 = 0x3ef5c28f;                  // 0.47999998927116394
      F7 = F5 * F7;
      F1 = F1 - F7;
      F1 = F1 * F8;
      F1 = F1 + F5;
      R12 = -0x3f800000;                // -4.0
      F1 = MAX(F1, F12);
      R12 = 0x40800000;                 // 4.0
      F1 = MIN(F1, F12);
      DM(I5, M6) = F1;
      R9 = R9 - 1;
      IF NE JUMP 0xbcea6f;                   // -> wr_dub123_loop_2.
      DM(22, I2) = R10;
      DM(23, I2) = R11;
      DM(25, I2) = R13;
      DM(26, I2) = R14;
      DM(27, I2) = R15;
      R0 = DM(31, I2);
      DM(24, I2) = R0;
      JUMP 0xbed4d3;                    // fxreturn
.dub123..end:
      .type dub123.,STT_FUNC;
