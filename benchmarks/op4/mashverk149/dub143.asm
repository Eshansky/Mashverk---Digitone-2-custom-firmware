.SECTION/PM seg_pmco;
.GLOBAL dub143.;
dub143.:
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
      IF NE JUMP 0xbcea1a;                   // -> wr_dub143_else_1.
      DM(24, I2) = R1;
.GLOBAL wr_dub143_else_1.;
wr_dub143_else_1.:
      R1 = DM(12, I2);
      R12 = 0x0;
      F1 = FLOAT R1 BY R12;
      R12 = 0x3bf8fc36;                 // 0.0075984252616763115
      F1 = F1 * F12;
      F2 = PASS F1;
      R12 = 0x3f570a3d;                 // 0.8399999737739563
      F2 = F2 - F12;
      R12 = 0x0;                        // 0.0
      F2 = MAX(F2, F12);
      R12 = 0x400ccccd;                 // 2.200000047683716
      F2 = F2 * F12;
      F1 = F1 + F2;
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
      R2 = DM(32, I2);
      R12 = 0x3f75c28f;                 // 0.9599999785423279
      F2 = F2 - F12;
      R12 = 0x0;                        // 0.0
      F2 = MAX(F2, F12);
      R12 = 0x40400000;                 // 3.0
      F2 = F2 * F12;
      F1 = MAX(F1, F2);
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
      R7 = DM(21, I2);
      R9 = DM(30, I2);
      R4 = DM(31, I2);
      R0 = DM(24, I2);
      R12 = 0xffe0;
      R10 = R10 AND R12;
      R2 = 0x2e5260;
      R6 = R10 - R4;
      R12 = 0xffff;
      R6 = R6 AND R12;
      COMP(R11,R4);
      IF LT JUMP 0xbceab0;                   // -> edge1.
      R12 = 0xffe0;
      COMP(R6,R12);
      IF GT JUMP 0xbceab0;                   // -> edge1.
      R0 = LSHIFT R6 BY 2;
      R0 = R9 + R0;
      I1 = R0;
      JUMP 0xbceb0b;                         // -> head1.
.GLOBAL edge1.;
edge1.:
      I1 = R2;
      R1 = R11 - R4;
      R12 = -0x1f;
      COMP(R1, R12);
      IF GE JUMP 0xbceadf;                   // -> wr_dub143_else_2.
      R5 = 0x0;
      DM(I1, M6) = F5;
      DM(I1, M6) = F5;
      DM(I1, M6) = F5;
      DM(I1, M6) = F5;
      DM(I1, M6) = F5;
      DM(I1, M6) = F5;
      DM(I1, M6) = F5;
      DM(I1, M6) = F5;
      DM(I1, M6) = F5;
      DM(I1, M6) = F5;
      DM(I1, M6) = F5;
      DM(I1, M6) = F5;
      DM(I1, M6) = F5;
      DM(I1, M6) = F5;
      DM(I1, M6) = F5;
      DM(I1, M6) = F5;
      DM(I1, M6) = F5;
      DM(I1, M6) = F5;
      DM(I1, M6) = F5;
      DM(I1, M6) = F5;
      DM(I1, M6) = F5;
      DM(I1, M6) = F5;
      DM(I1, M6) = F5;
      DM(I1, M6) = F5;
      DM(I1, M6) = F5;
      DM(I1, M6) = F5;
      DM(I1, M6) = F5;
      DM(I1, M6) = F5;
      DM(I1, M6) = F5;
      DM(I1, M6) = F5;
      DM(I1, M6) = F5;
      DM(I1, M6) = F5;
      JUMP 0xbceb06;                         // -> wr_dub143_fi_3.
.GLOBAL wr_dub143_else_2.;
wr_dub143_else_2.:
      LCNTR = 32, DO stage1 UNTIL LCE;
      R5 = 0x0;
      R1 = PASS R1;
      IF LT JUMP 0xbceafd;                   // -> ready1.
      R12 = 0xffff;
      R0 = R6 AND R12;
      R0 = LSHIFT R0 BY 2;
      R0 = R9 + R0;
      I3 = R0;
      R5 = DM(0, I3);
.GLOBAL ready1.;
ready1.:
      R6 = R6 + 1;
      R1 = R1 + 1;
stage1:
      DM(I1, M6) = F5;
.GLOBAL wr_dub143_fi_3.;
wr_dub143_fi_3.:
      I1 = R2;
      R2 = 0x2009e000;
.GLOBAL head1.;
head1.:
      R3 = DM(24, I2);
      COMP(R3,R4);
      IF EQ JUMP 0xbceb84;                   // -> single.
      R6 = R10 - R3;
      R12 = 0xffff;
      R6 = R6 AND R12;
      COMP(R11,R3);
      IF LT JUMP 0xbceb2c;                   // -> edge0.
      R12 = 0xffe0;
      COMP(R6,R12);
      IF GT JUMP 0xbceb2c;                   // -> edge0.
      R0 = LSHIFT R6 BY 2;
      R0 = R9 + R0;
      I0 = R0;
      JUMP 0xbceb84;                         // -> head0.
.GLOBAL edge0.;
edge0.:
      I0 = R2;
      R1 = R11 - R3;
      R12 = -0x1f;
      COMP(R1, R12);
      IF GE JUMP 0xbceb5b;                   // -> wr_dub143_else_4.
      R5 = 0x0;
      DM(I0, M6) = F5;
      DM(I0, M6) = F5;
      DM(I0, M6) = F5;
      DM(I0, M6) = F5;
      DM(I0, M6) = F5;
      DM(I0, M6) = F5;
      DM(I0, M6) = F5;
      DM(I0, M6) = F5;
      DM(I0, M6) = F5;
      DM(I0, M6) = F5;
      DM(I0, M6) = F5;
      DM(I0, M6) = F5;
      DM(I0, M6) = F5;
      DM(I0, M6) = F5;
      DM(I0, M6) = F5;
      DM(I0, M6) = F5;
      DM(I0, M6) = F5;
      DM(I0, M6) = F5;
      DM(I0, M6) = F5;
      DM(I0, M6) = F5;
      DM(I0, M6) = F5;
      DM(I0, M6) = F5;
      DM(I0, M6) = F5;
      DM(I0, M6) = F5;
      DM(I0, M6) = F5;
      DM(I0, M6) = F5;
      DM(I0, M6) = F5;
      DM(I0, M6) = F5;
      DM(I0, M6) = F5;
      DM(I0, M6) = F5;
      DM(I0, M6) = F5;
      DM(I0, M6) = F5;
      JUMP 0xbceb82;                         // -> wr_dub143_fi_5.
.GLOBAL wr_dub143_else_4.;
wr_dub143_else_4.:
      LCNTR = 32, DO stage0 UNTIL LCE;
      R5 = 0x0;
      R1 = PASS R1;
      IF LT JUMP 0xbceb79;                   // -> ready0.
      R12 = 0xffff;
      R0 = R6 AND R12;
      R0 = LSHIFT R0 BY 2;
      R0 = R9 + R0;
      I3 = R0;
      R5 = DM(0, I3);
.GLOBAL ready0.;
ready0.:
      R6 = R6 + 1;
      R1 = R1 + 1;
stage0:
      DM(I0, M6) = F5;
.GLOBAL wr_dub143_fi_5.;
wr_dub143_fi_5.:
      I0 = R2;
.GLOBAL head0.;
head0.:
.GLOBAL single.;
single.:
      R0 = LSHIFT R10 BY 2;
      R0 = R9 + R0;
      I3 = R0;
      R12 = 0x20;
      R10 = R10 + R12;
      R11 = R11 + R12;
      R12 = 0xffff;
      R10 = R10 AND R12;
      R12 = 0x10000;
      R11 = MIN(R11, R12);
      DM(22, I2) = R10;
      DM(23, I2) = R11;
      R10 = DM(33, I2);
      R11 = DM(34, I2);
      R9 = DM(35, I2);
      COMP(R3,R4);
      IF EQ JUMP 0xbcec49;                   // -> stream.
      R4 = DM(32, I2);
      R6 = 0x0;                         // 0.0
      LCNTR = 32, DO dubfade UNTIL LCE;
      R5 = DM(I4,M6);
      R12 = 0x7f800000;
      R0 = R5 AND R12;
      COMP(R0,R12);
      IF EQ R5 = R5 - R5;
      R0 = 0x40800000;                  // 4.0
      F5 = CLIP F5 BY F0;
      R1 = DM(I1, M6);
      R2 = DM(I0, M6);
      F1 = F1 - F2;
      F1 = F1 * F6;
      F1 = F1 + F2;
      R12 = 0x3d000000;                 // 0.03125
      F6 = F6 + F12;
      F1 = F1 - F13;
      F2 = F1 * F10;
      F13 = F13 + F2;
      F1 = F1 - F14;
      F1 = F1 * F11;
      F14 = F14 + F1;
      F2 = ABS F14;
      F2 = F2 * F9;
      R12 = 0x3f800000;                 // 1.0
      F2 = F2 + F12;
      F3 = RECIPS F2;
      F2 = F2 * F3;
      R12 = 0x40000000;                 // 2.0
      F2 = F12 - F2;
      F3 = F3 * F2;
      F1 = F14 * F3;
      F3 = F1 * F4;
      F3 = F3 + F5;
      R12 = 0x40400000;                 // 3.0
      F3 = CLIP F3 BY F12;
      DM(I3, M6) = F3;
      F2 = ABS F5;
      R12 = 0x3f7fee4e;                 // 0.9997299909591675
      F15 = F15 * F12;
      F15 = MAX(F15, F2);
      R3 = DM(36, I2);
      F3 = F3 * F15;
      R12 = 0x3f800000;                 // 1.0
      F3 = F3 + F12;
      F2 = RECIPS F3;
      F1 = F1 * F2;
      F8 = F8 + F7;
      F1 = F1 - F5;
      F1 = F1 * F8;
      F1 = F1 + F5;
      F1 = CLIP F1 BY F0;
dubfade:
      DM(I5, M6) = F1;
      JUMP 0xbcecd7;                         // -> states.
.GLOBAL stream.;
stream.:
      R4 = DM(32, I2);
      R6 = DM(36, I2);
      LCNTR = 32, DO dubsteady UNTIL LCE;
      R5 = DM(I4,M6);
      R12 = 0x7f800000;
      R0 = R5 AND R12;
      COMP(R0,R12);
      IF EQ R5 = R5 - R5;
      R0 = 0x40800000;                  // 4.0
      F5 = CLIP F5 BY F0;
      R1 = DM(I1, M6);
      F1 = F1 - F13;
      F2 = F1 * F10;
      F13 = F13 + F2;
      F1 = F1 - F14;
      F1 = F1 * F11;
      F14 = F14 + F1;
      F2 = ABS F14;
      F2 = F2 * F9;
      R12 = 0x3f800000;                 // 1.0
      F2 = F2 + F12;
      F3 = RECIPS F2;
      F2 = F2 * F3;
      R12 = 0x40000000;                 // 2.0
      F2 = F12 - F2;
      F3 = F3 * F2;
      F1 = F14 * F3;
      F3 = F1 * F4;
      F3 = F3 + F5;
      R12 = 0x40400000;                 // 3.0
      F3 = CLIP F3 BY F12;
      DM(I3, M6) = F3;
      F2 = ABS F5;
      R12 = 0x3f7fee4e;                 // 0.9997299909591675
      F15 = F15 * F12;
      F15 = MAX(F15, F2);
      F3 = F6 * F15;
      R12 = 0x3f800000;                 // 1.0
      F3 = F3 + F12;
      F2 = RECIPS F3;
      F1 = F1 * F2;
      F8 = F8 + F7;
      F1 = F1 - F5;
      F1 = F1 * F8;
      F1 = F1 + F5;
      F1 = CLIP F1 BY F0;
dubsteady:
      DM(I5, M6) = F1;
      JUMP 0xbcecd7;                         // -> states.
.GLOBAL states.;
states.:
      DM(25, I2) = R13;
      DM(26, I2) = R14;
      DM(27, I2) = R15;
      R0 = DM(31, I2);
      DM(24, I2) = R0;
      JUMP 0xbed4d3;                    // fxreturn
.dub143..end:
      .type dub143.,STT_FUNC;
