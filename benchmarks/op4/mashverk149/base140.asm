.SECTION/PM seg_pmco;
.GLOBAL base140.;
base140.:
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
      IF EQ JUMP 0xbf4df8;                   // -> next140.
      DM(0x200e9680) = R0;
      DM(1, I2) = R4;
      R12 = LSHIFT R8 BY 7;
      R13 = LSHIFT R8 BY 4;
      R12 = R12 + R13;
      R13 = LSHIFT R8 BY 1;
      R10 = R12 + R13;
      R12 = 0x25c5cc;
      R0 = R12 + R10;
      R12 = 0x2;
      R1 = R0 AND R12;
      R12 = -0x4;
      R0 = R0 AND R12;
      I1 = R0;
      R6 = DM(0, I1);
      R1 = PASS R1;
      IF EQ JUMP 0xbf4d5d;                   // -> wr_base140_else_1.
      R6 = LSHIFT R6 BY -16;
.GLOBAL wr_base140_else_1.;
wr_base140_else_1.:
      R12 = 0xffff;
      R6 = R6 AND R12;
      R12 = 0x25c5ce;
      R0 = R12 + R10;
      R12 = 0x2;
      R1 = R0 AND R12;
      R12 = -0x4;
      R0 = R0 AND R12;
      I1 = R0;
      R7 = DM(0, I1);
      R1 = PASS R1;
      IF EQ JUMP 0xbf4d78;                   // -> wr_base140_else_2.
      R7 = LSHIFT R7 BY -16;
.GLOBAL wr_base140_else_2.;
wr_base140_else_2.:
      R12 = 0xffff;
      R7 = R7 AND R12;
      R7 = LSHIFT R7 BY -1;
      R12 = PASS R6;
      R6 = R12 + R7;
      R6 = LSHIFT R6 BY -9;
      R12 = 0x3f;
      R6 = MIN(R6, R12);
      R6 = LSHIFT R6 BY 2;
      R12 = 0x200e9700;
      R6 = R12 + R6;
      I1 = R6;
      R7 = DM(0, I1);
      R1 = LSHIFT R8 BY 8;
      R12 = 0x257ee8;
      R1 = R12 + R1;
      I1 = R1;
      I4 = R1;
      R9 = DM(2, I2);
      R10 = DM(3, I2);
      F4 = F4 - F5;
      R12 = 0x3cb851ec;                 // 0.02250000089406967
      F4 = F4 * F12;
      R12 = 0x3f3851ec;                 // 0.7200000286102295
      F5 = F5 * F12;
      LCNTR = 32, DO end140 UNTIL LCE;
      R1 = DM(32, I1);
      R0 = DM(I1, M6);
      F2 = F0 - F9;
      F3 = F1 - F10;
      F2 = F2 * F7;
      F3 = F3 * F7;
      F9 = F9 + F2;
      F10 = F10 + F3;
      F2 = F9 + F9;
      F3 = F10 + F10;
      F2 = F2 - F0;
      F3 = F3 - F1;
      F5 = F5 + F4;
      F2 = F2 * F5;
      F3 = F3 * F5;
      F0 = F0 + F2;
      F1 = F1 - F3;
      DM(32, I4) = R1;
end140:
      DM(I4, M6) = F0;
      R0 = DM(0, I2);
      R0 = PASS R0;
      IF NE JUMP 0xbf4df4;                   // -> wr_base140_else_3.
      R9 = 0x0;
      R10 = 0x0;
.GLOBAL wr_base140_else_3.;
wr_base140_else_3.:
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
.base140..end:
      .type base140.,STT_FUNC;
