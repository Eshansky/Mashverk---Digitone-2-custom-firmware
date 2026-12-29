.SECTION/PM seg_pmco;
.GLOBAL comp143.;
comp143.:
      R0 = DM(0, I2);
      R12 = 0x80;
      R0 = R0 AND R12;
      IF EQ JUMP 0xbd4000;              // Disperser
      R0 = 0x0;
      DM(40, I2) = R0;
      R12 = LSHIFT R9 BY 7;
      R13 = LSHIFT R9 BY 4;
      R12 = R12 + R13;
      R13 = LSHIFT R9 BY 1;
      R10 = R12 + R13;
      R12 = 0x25c57c;
      R0 = R12 + R10;
      R12 = 0x2;
      R1 = R0 AND R12;
      R12 = -0x4;
      R0 = R0 AND R12;
      I1 = R0;
      R6 = DM(0, I1);
      R1 = PASS R1;
      IF EQ JUMP 0xbce42f;                   // -> wr_comp143_else_1.
      R6 = LSHIFT R6 BY -16;
.GLOBAL wr_comp143_else_1.;
wr_comp143_else_1.:
      R12 = 0xffff;
      R6 = R6 AND R12;
      R12 = 0xfff0;
      R0 = R6 AND R12;
      R12 = 0xda40;
      COMP(R0,R12);
      IF NE JUMP 0xbce48d;                   // -> solo.
      R12 = 0xf;
      R6 = R6 AND R12;
      COMP(R6,R9);
      IF EQ JUMP 0xbce48d;                   // -> solo.
      IF GT JUMP 0xbce472;                   // -> first.
      R0 = LSHIFT R6 BY 8;
      R12 = 0x200de000;
      R0 = R12 + R0;
      I3 = R0;
      R0 = DM(40, I3);
      R12 = 0x1;
      R1 = R12 + R9;
      COMP(R0,R1);
      IF NE JUMP 0xbce48d;                   // -> solo.
      R0 = DM(0, I3);
      R1 = DM(0, I2);
      COMP(R0,R1);
      IF NE JUMP 0xbce48d;                   // -> solo.
      R6 = DM(41, I3);
      R7 = DM(42, I3);
      R10 = DM(43, I3);
      R11 = DM(44, I3);
      R13 = DM(45, I3);
      JUMP 0xbce5ba;                         // -> audio.
.GLOBAL first.;
first.:
      R0 = LSHIFT R6 BY 2;
      R12 = 0x254a60;
      R0 = R12 + R0;
      I1 = R0;
      R0 = DM(0, I1);
      R0 = PASS R0;
      IF NE JUMP 0xbce485;                   // -> wr_comp143_else_2.
      JUMP 0xbce48d;                         // -> solo.
.GLOBAL wr_comp143_else_2.;
wr_comp143_else_2.:
      I3 = R0;
      R12 = 0x1;
      R0 = R12 + R6;
      DM(40, I2) = R0;
.GLOBAL solo.;
solo.:
      R0 = DM(15, I2);
      R0 = LSHIFT R0 BY 5;
      R12 = 0x200ea000;
      R0 = R12 + R0;
      I1 = R0;
      R4 = DM(4, I1);
      R6 = 0x0;
      R0 = I4;
      I1 = R0;
      R2 = DM(23, I2);
      R4 = PASS R4;
      IF NE JUMP 0xbce4a9;                   // -> wr_comp143_else_3.
      R2 = 0x0;
.GLOBAL wr_comp143_else_3.;
wr_comp143_else_3.:
      LCNTR = 32, DO peak0 UNTIL LCE;
      R5 = DM(I1, M6);
      R12 = 0x7f800000;
      R0 = R5 AND R12;
      COMP(R0,R12);
      IF EQ R5 = R5 - R5;
      F3 = F5 - F2;
      F0 = F3 * F4;
      F2 = F2 + F0;
      F3 = ABS F3;
peak0:
      F6 = MAX(F6, F3);
      DM(23, I2) = R2;
      R0 = DM(40, I2);
      R0 = PASS R0;
      IF NE JUMP 0xbce4d5;                   // -> wr_comp143_else_4.
      JUMP 0xbce500;                         // -> detected.
.GLOBAL wr_comp143_else_4.;
wr_comp143_else_4.:
      R2 = DM(24, I2);
      R4 = PASS R4;
      IF NE JUMP 0xbce4dd;                   // -> wr_comp143_else_5.
      R2 = 0x0;
.GLOBAL wr_comp143_else_5.;
wr_comp143_else_5.:
      LCNTR = 32, DO peak1 UNTIL LCE;
      R5 = DM(I3, M6);
      R12 = 0x7f800000;
      R0 = R5 AND R12;
      COMP(R0,R12);
      IF EQ R5 = R5 - R5;
      F3 = F5 - F2;
      F0 = F3 * F4;
      F2 = F2 + F0;
      F3 = ABS F3;
peak1:
      F6 = MAX(F6, F3);
      DM(24, I2) = R2;
.GLOBAL detected.;
detected.:
      R12 = 0x39800000;                 // 0.000244140625
      F6 = MAX(F6, F12);
      R12 = 0x3f800000;
      R6 = R6 - R12;
      R12 = 0x7fffff;
      R2 = R6 AND R12;
      R12 = -0x17;
      F2 = FLOAT R2 BY R12;
      R12 = 0x3f800000;                 // 1.0
      F3 = F12 - F2;
      F3 = F2 * F3;
      R12 = 0x3eb020c5;                 // 0.3440000116825104
      F3 = F3 * F12;
      R12 = -0x17;
      F6 = FLOAT R6 BY R12;
      F6 = F6 + F3;
      R0 = DM(11, I2);
      R0 = LSHIFT R0 BY 5;
      R12 = 0x200ea000;
      R0 = R12 + R0;
      I1 = R0;
      R1 = DM(0, I1);
      F6 = F6 - F1;
      R12 = 0x0;
      F6 = MAX(F6, F12);
      R0 = DM(12, I2);
      R0 = LSHIFT R0 BY 5;
      R12 = 0x200ea000;
      R0 = R12 + R0;
      I1 = R0;
      R1 = DM(1, I1);
      F6 = F6 * F1;
      R0 = DM(16, I2);
      R0 = LSHIFT R0 BY 5;
      R0 = R12 + R0;
      I1 = R0;
      R1 = DM(5, I1);
      F6 = MIN(F6, F1);
      R12 = 0x17;
      R1 = FIX F6 BY R12;
      R12 = 0x7fffff;
      R2 = R1 AND R12;
      R12 = -0x17;
      F2 = FLOAT R2 BY R12;
      R12 = 0x3f800000;                 // 1.0
      F3 = F12 - F2;
      F3 = F2 * F3;
      R12 = 0x3eb020c5;                 // 0.3440000116825104
      F3 = F3 * F12;
      F6 = F6 + F3;
      R12 = 0x17;
      R1 = FIX F6 BY R12;
      R12 = 0x3f800000;
      R1 = R12 - R1;
      F7 = F12 - F1;
      R6 = DM(22, I2);
      R0 = DM(13, I2);
      R0 = LSHIFT R0 BY 5;
      R12 = 0x200ea000;
      R0 = R12 + R0;
      I1 = R0;
      R10 = DM(2, I1);
      R0 = DM(14, I2);
      R0 = LSHIFT R0 BY 5;
      R0 = R12 + R0;
      I1 = R0;
      R1 = DM(3, I1);
      COMP(F7,F6);
      IF LT R10 = PASS R1;
      R0 = DM(17, I2);
      R0 = LSHIFT R0 BY 5;
      R12 = 0x200ea000;
      R0 = R12 + R0;
      I1 = R0;
      R13 = DM(6, I1);
      R11 = DM(25, I2);
      R11 = PASS R11;
      IF NE JUMP 0xbce5ab;                   // -> wr_comp143_else_6.
      R11 = 0x3f800000;                 // 1.0
.GLOBAL wr_comp143_else_6.;
wr_comp143_else_6.:
      F13 = F13 - F11;
      R12 = 0x3d000000;                 // 0.03125
      F13 = F13 * F12;
      DM(41, I2) = R6;
      DM(42, I2) = R7;
      DM(43, I2) = R10;
      DM(44, I2) = R11;
      DM(45, I2) = R13;
.GLOBAL audio.;
audio.:
      R14 = DM(21, I2);
      R8 = DM(19, I2);
      R15 = 0x3f800000;                 // 1.0
      R4 = 0x40800000;                  // 4.0
      LCNTR = 32, DO gainend UNTIL LCE;
      R5 = DM(I4,M6);
      R12 = 0x7f800000;
      R0 = R5 AND R12;
      COMP(R0,R12);
      IF EQ R5 = R5 - R5;
      F1 = F7 - F6;
      F1 = F1 * F10;
      F6 = F6 + F1;
      F3 = F15 - F6;
      F11 = F11 + F13;
      F3 = F3 * F11;
      F3 = F3 * F5;
      F8 = F8 + F14;
      F3 = F3 - F5;
      F3 = F3 * F8;
      F3 = F3 + F5;
      F3 = CLIP F3 BY F4;
gainend:
      DM(I5, M6) = F3;
      DM(22, I2) = R6;
      DM(25, I2) = R11;
      F0 = F6 * F8;
      R12 = 0x3f800000;                 // 1.0
      F0 = F12 - F0;
      R12 = 0x3d800000;                 // 0.0625
      F0 = MAX(F0, F12);
      R12 = 0x3f800000;
      R0 = R12 - R0;
      R12 = 0x100000;
      R0 = R12 + R0;
      R6 = LSHIFT R0 BY -21;
      R12 = 0xf;
      R6 = MIN(R6, R12);
      R12 = 0x0;
      R6 = MAX(R6, R12);
      R10 = LSHIFT R9 BY 1;
      R12 = 0x25cee6;
      R0 = R12 + R10;
      R12 = 0x2;
      R1 = R0 AND R12;
      R12 = -0x4;
      R0 = R0 AND R12;
      I1 = R0;
      R5 = DM(0, I1);
      R1 = PASS R1;
      IF EQ JUMP 0xbce63c;                   // -> wr_comp143_else_7.
      R5 = LSHIFT R5 BY -16;
.GLOBAL wr_comp143_else_7.;
wr_comp143_else_7.:
      R12 = 0xffff;
      R5 = R5 AND R12;
      R12 = 0xf;
      R5 = R5 AND R12;
      R5 = LSHIFT R5 BY 2;
      R12 = 0x200e9700;
      R5 = R12 + R5;
      I1 = R5;
      R0 = DM(0, I1);
      R6 = MAX(R6, R0);
      DM(0, I1) = R6;
      JUMP 0xbed4d3;                    // fxreturn
.comp143..end:
      .type comp143.,STT_FUNC;
