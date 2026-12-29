.SECTION/PM seg_pmco;
.GLOBAL base143.;
base143.:
      DM(0x200e96b0) = R4;
      DM(0x200e96b4) = R5;
      DM(0x200e96b8) = R6;
      DM(0x200e96bc) = R7;
      DM(0x200e96c0) = R8;
      DM(0x200e96c4) = R9;
      DM(0x200e96c8) = R10;
      DM(0x200e96cc) = R11;
      DM(0x200e96d4) = R13;
      R8 = 0x0;
      R0 = 0x0;
      DM(0x200e9680) = R0;
.GLOBAL scan140.;
scan140.:
      R0 = LSHIFT R8 BY 4;
      R12 = 0x200e9580;
      R0 = R12 + R0;
      I2 = R0;
      R4 = DM(0, I2);
      R5 = DM(1, I2);
      R0 = R4 OR R5;
      IF EQ JUMP 0xbf4e50;                   // -> next140.
      DM(0x200e9680) = R0;
      DM(1, I2) = R4;
      R12 = LSHIFT R8 BY 7;
      R13 = LSHIFT R8 BY 4;
      R12 = R12 + R13;
      R13 = LSHIFT R8 BY 1;
      R10 = R12 + R13;
      R12 = 0x25c5ba;
      R0 = R12 + R10;
      R12 = 0x2;
      R1 = R0 AND R12;
      R12 = -0x4;
      R0 = R0 AND R12;
      I1 = R0;
      R6 = DM(0, I1);
      R1 = PASS R1;
      IF EQ JUMP 0xbf4d5d;                   // -> wr_base143_else_1.
      R6 = LSHIFT R6 BY -16;
.GLOBAL wr_base143_else_1.;
wr_base143_else_1.:
      R12 = 0xffff;
      R6 = R6 AND R12;
      R12 = 0x7f00;
      R6 = MIN(R6, R12);
      R0 = LSHIFT R6 BY -8;
      R0 = LSHIFT R0 BY 4;
      R12 = 0x200e7400;
      R0 = R12 + R0;
      I1 = R0;
      R7 = DM(0, I1);
      R11 = DM(4, I1);
      F11 = F11 - F7;
      R12 = 0xff;
      R6 = R6 AND R12;
      R12 = -0x8;
      F6 = FLOAT R6 BY R12;
      F11 = F11 * F6;
      F7 = F7 + F11;
      R12 = 0x3f000000;                 // 0.5
      COMP(F4,F12);
      IF LT JUMP 0xbf4d8b;                   // -> sign0.
      R12 = 0x3f800000;                 // 1.0
      F4 = F4 - F12;
.GLOBAL sign0.;
sign0.:
      R12 = 0x40020821;                 // 2.0317461490631104
      F4 = F4 * F12;
      R12 = -0x40800000;                // -1.0
      F4 = MAX(F4, F12);
      R12 = 0x3f000000;                 // 0.5
      COMP(F5,F12);
      IF LT JUMP 0xbf4d9f;                   // -> sign1.
      R12 = 0x3f800000;                 // 1.0
      F5 = F5 - F12;
.GLOBAL sign1.;
sign1.:
      R12 = 0x40020821;                 // 2.0317461490631104
      F5 = F5 * F12;
      R12 = -0x40800000;                // -1.0
      F5 = MAX(F5, F12);
      F2 = F4 * F4;
      R12 = 0x3e800000;                 // 0.25
      F2 = F2 * F12;
      R12 = 0x3f400000;                 // 0.75
      F3 = F4 * F12;
      F4 = F2 - F3;
      F13 = F2 + F3;
      F2 = F5 * F5;
      R12 = 0x3e800000;                 // 0.25
      F2 = F2 * F12;
      R12 = 0x3f400000;                 // 0.75
      F3 = F5 * F12;
      F5 = F2 - F3;
      F6 = F2 + F3;
      R12 = 0x3f800000;                 // 1.0
      F0 = F13 + F12;
      F11 = F0 * F7;
      F2 = F11 + F12;
      F3 = RECIPS F2;
      F2 = F2 * F3;
      R12 = 0x40000000;                 // 2.0
      F2 = F12 - F2;
      F2 = F2 * F3;
      F11 = F11 * F2;
      R12 = 0x3f800000;                 // 1.0
      F0 = F4 + F12;
      F7 = F0 * F7;
      F2 = F7 + F12;
      F3 = RECIPS F2;
      F2 = F2 * F3;
      R12 = 0x40000000;                 // 2.0
      F2 = F12 - F2;
      F2 = F2 * F3;
      F7 = F7 * F2;
      R12 = 0x3d000000;                 // 0.03125
      F4 = F4 - F5;
      F13 = F13 - F6;
      F4 = F4 * F12;
      F13 = F13 * F12;
      R1 = LSHIFT R8 BY 8;
      R12 = 0x257ee8;
      R1 = R12 + R1;
      I1 = R1;
      I4 = R1;
      R9 = DM(2, I2);
      R10 = DM(3, I2);
      LCNTR = 32, DO end140 UNTIL LCE;
      R1 = DM(32, I1);
      R0 = DM(I1, M6);
      F5 = F5 + F4;
      F6 = F6 + F13;
      F2 = F0 - F9;
      F2 = F2 * F7;
      F3 = F9 + F2;
      F9 = F3 + F2;
      F3 = F0 - F3;
      F3 = F3 * F5;
      F0 = F0 + F3;
      F2 = F1 - F10;
      F2 = F2 * F11;
      F3 = F10 + F2;
      F10 = F3 + F2;
      F3 = F1 - F3;
      F3 = F3 * F6;
      F1 = F1 + F3;
      DM(32, I4) = R1;
end140:
      DM(I4, M6) = F0;
      R0 = DM(0, I2);
      R0 = PASS R0;
      IF NE JUMP 0xbf4e4c;                   // -> wr_base143_else_2.
      R9 = 0x0;
      R10 = 0x0;
.GLOBAL wr_base143_else_2.;
wr_base143_else_2.:
      DM(2, I2) = R9;
      DM(3, I2) = R10;
.GLOBAL next140.;
next140.:
      R8 = R8 + 1;
      R12 = 0x10;
      COMP(R8,R12);
      IF LT JUMP 0xbf4d22;                   // -> scan140.
      R4 = DM(0x200e96b0);
      R5 = DM(0x200e96b4);
      R6 = DM(0x200e96b8);
      R7 = DM(0x200e96bc);
      R8 = DM(0x200e96c0);
      R9 = DM(0x200e96c4);
      R10 = DM(0x200e96c8);
      R11 = DM(0x200e96cc);
      R13 = DM(0x200e96d4);
      I5 = 0x002578b8;
      JUMP 0x1c1f9f;                    // resume
.base143..end:
      .type base143.,STT_FUNC;
