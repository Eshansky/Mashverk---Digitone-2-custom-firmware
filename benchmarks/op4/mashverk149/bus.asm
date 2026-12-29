.SECTION/PM seg_pmco;
.GLOBAL bus.;
bus.:
      R9 = DM(0x2dde80);
      R12 = LSHIFT R9 BY 7;
      R13 = LSHIFT R9 BY 4;
      R12 = R12 + R13;
      R13 = LSHIFT R9 BY 1;
      R10 = R12 + R13;
      R12 = 0x25c564;
      R0 = R12 + R10;
      R12 = 0x2;
      R1 = R12 + R0;
      R12 = -0x4;
      R2 = R0 AND R12;
      I1 = R2;
      R2 = R1 AND R12;
      I3 = R2;
      R12 = 0x2;
      R8 = R0 AND R12;
      R8 = LSHIFT R8 BY 3;
      R12 = -0x10;
      R11 = R8 + R12;
      R12 = 0x0;
      R8 = R12 - R8;
      R7 = 0xffff;
      R4 = DM(4, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R6 = LSHIFT R4 BY -11;
      R12 = 0xf;
      R6 = R6 AND R12;
      R4 = DM(5, I3);
      R4 = LSHIFT R4 BY R11;
      R4 = R4 AND R7;
      R12 = 0x4752;
      COMP(R4,R12);
      IF NE JUMP 0xbf48ec;                   // -> simple.
      R4 = DM(4, I3);
      R4 = LSHIFT R4 BY R11;
      R4 = R4 AND R7;
      R4 = LSHIFT R4 BY -8;
      R12 = 0x7f;
      R4 = R4 AND R12;
      R4 = LSHIFT R4 BY 5;
      R12 = 0x200ea000;
      R4 = R12 + R4;
      I4 = R4;
      R4 = DM(7, I4);
      DM(0x200e9f98) = R4;
      R4 = DM(5, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      JUMP 0xbf48f4;                         // -> extra.
.GLOBAL simple.;
simple.:
      R4 = 0x40ab0a3d;                  // 5.34499979019165
      DM(0x200e9f98) = R4;
      R4 = 0x0;
.GLOBAL extra.;
extra.:
      DM(0x200e9f94) = R4;
      R4 = DM(8, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R10 = LSHIFT R4 BY -14;
      R12 = 0x1;
      R10 = R10 AND R12;
      R4 = DM(9, I3);
      R4 = LSHIFT R4 BY R11;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R12 = -0xf;
      F4 = FLOAT R4 BY R12;
      R8 = LSHIFT R9 BY 2;
      R12 = 0x200e9f10;
      R8 = R8 + R12;
      I1 = R8;
      DM(0, I1) = R4;
      R8 = LSHIFT R9 BY 2;
      R12 = 0x200a7100;
      R0 = R8 + R12;
      I1 = R0;
      R4 = DM(0, I1);
      R12 = 0x38;
      COMP(R4, R12);
      IF LT JUMP 0xbf4959;                   // -> routed.
      R0 = LSHIFT R8 BY 3;
      R0 = R8 + R0;
      R8 = LSHIFT R8 BY 1;
      R0 = R8 + R0;
      R12 = 0x2547bc;
      R0 = R12 + R0;
      I3 = R0;
      R2 = DM(0, I3);
      R12 = 0x4;
      COMP(R2, R12);
      IF LT JUMP 0xbf4955;                   // -> listening.
      IF GT JUMP 0xbf4959;                   // -> routed.
      R2 = DM(3, I3);
      R12 = 0x7fffffff;
      R2 = R2 AND R12;
      R12 = 0x37800000;
      COMP(R2, R12);
      IF LT JUMP 0xbf4959;                   // -> routed.
.GLOBAL listening.;
listening.:
      R0 = 0x0;
      DM(0, I1) = R0;
.GLOBAL routed.;
routed.:
      R8 = LSHIFT R9 BY 1;
      R12 = 0x25cee6;
      R0 = R12 + R8;
      R12 = 0x2;
      R1 = R0 AND R12;
      R12 = -0x4;
      R0 = R0 AND R12;
      I1 = R0;
      R5 = DM(0, I1);
      R1 = PASS R1;
      IF EQ JUMP 0xbf4973;                   // -> wr_bus_else_1.
      R5 = LSHIFT R5 BY -16;
.GLOBAL wr_bus_else_1.;
wr_bus_else_1.:
      R12 = 0xffff;
      R5 = R5 AND R12;
      R12 = 0xf;
      R5 = R5 AND R12;
      R2 = 0x1;
      R3 = LSHIFT R2 BY R5;
      R4 = DM(0x200e9f00);
      R4 = R4 OR R3;
      DM(0x200e9f00) = R4;
      R3 = LSHIFT R2 BY R6;
      R4 = DM(0x200e9f04);
      R4 = R4 AND R3;
      R0 = DM(0x2ddfa8);
      I3 = R0;
      R4 = PASS R4;
      IF EQ JUMP 0xbf4997;                   // -> wr_bus_else_2.
      JUMP 0xbf4a7b;                         // -> blocked.
.GLOBAL wr_bus_else_2.;
wr_bus_else_2.:
      COMP(R5,R6);
      IF EQ JUMP 0xbf4a7b;                   // -> blocked.
      R3 = LSHIFT R2 BY R9;
      R4 = DM(0x200e9f08);
      R4 = R4 OR R3;
      DM(0x200e9f08) = R4;
      R6 = LSHIFT R6 BY 8;
      R12 = 0x258f68;
      R6 = R12 + R6;
      I1 = R6;
      R7 = DM(0x200e9f94);
      R7 = PASS R7;
      IF NE JUMP 0xbf49b8;                   // -> wr_bus_else_3.
      JUMP 0xbf4a14;                         // -> single.
.GLOBAL wr_bus_else_3.;
wr_bus_else_3.:
      R12 = 0x1;
      R2 = LSHIFT R12 BY R5;
      R0 = DM(0x200e9f04);
      R0 = R0 OR R2;
      R12 = 0xffff;
      R0 = R0 XOR R12;
      R7 = R7 AND R0;
      R8 = LSHIFT R5 BY 8;
      R12 = 0x200eb000;
      R8 = R12 + R8;
      R4 = DM(0x200e9f90);
      R0 = R4 AND R2;
      IF NE JUMP 0xbf4a12;                   // -> cached.
      R4 = R4 OR R2;
      DM(0x200e9f90) = R4;
      I4 = R8;
      LCNTR = 64, DO copybase UNTIL LCE;
      R0 = DM(I1, M6);
copybase:
      DM(I4, M6) = F0;
      R6 = 0x258f68;
.GLOBAL findsrc.;
findsrc.:
      R7 = PASS R7;
      IF NE JUMP 0xbf49ee;                   // -> wr_bus_else_4.
      JUMP 0xbf4a12;                         // -> cached.
.GLOBAL wr_bus_else_4.;
wr_bus_else_4.:
      R12 = 0x1;
      R0 = R7 AND R12;
      IF EQ JUMP 0xbf4a08;                   // -> nextsrc.
      I1 = R6;
      I4 = R8;
      LCNTR = 64, DO addend UNTIL LCE;
      R0 = DM(I1, M6);
      R1 = DM(0, I4);
      F0 = F0 + F1;
addend:
      DM(I4, M6) = F0;
.GLOBAL nextsrc.;
nextsrc.:
      R12 = 0x100;
      R6 = R12 + R6;
      R7 = LSHIFT R7 BY -1;
      JUMP 0xbf49e7;                         // -> findsrc.
.GLOBAL cached.;
cached.:
      I1 = R8;
.GLOBAL single.;
single.:
      R8 = LSHIFT R9 BY 2;
      R12 = 0x200e9f10;
      R8 = R8 + R12;
      I4 = R8;
      R4 = DM(0, I4);
      R5 = DM(16, I4);
      DM(16, I4) = R4;
      R2 = DM(0x200e9f0c);
      R2 = R2 AND R3;
      IF NE JUMP 0xbf4a2b;                   // -> ramp.
      R5 = PASS R4;
.GLOBAL ramp.;
ramp.:
      F4 = F4 - F5;
      R12 = 0x3d000000;                 // 0.03125
      F4 = F4 * F12;
      R6 = 0x3f800000;                  // 1.0
      R12 = 0x0;
      COMP(R10,R12);
      IF EQ JUMP 0xbf4a3c;                   // -> left.
      R6 = -0x40800000;                 // -1.0
.GLOBAL left.;
left.:
      F4 = F4 * F6;
      F5 = F5 * F6;
      R6 = 0x3f000000;                  // 0.5
      R11 = DM(0x200e9f98);
      R7 = DM(36, I4);
      DM(36, I4) = R11;
      R2 = DM(0x200e9f0c);
      R2 = R2 AND R3;
      IF EQ R7 = PASS R11;
      F11 = F11 - F7;
      R12 = 0x3d000000;                 // 0.03125
      F11 = F11 * F12;
      LCNTR = 32, DO copyend UNTIL LCE;
      R1 = DM(32, I1);
      R0 = DM(I1, M6);
      F2 = F0 - F1;
      F0 = F0 + F1;
      F5 = F5 + F4;
      F0 = F0 * F6;
      F2 = F2 * F5;
      F0 = F0 + F2;
      F7 = F7 + F11;
      F0 = F0 * F7;
copyend:
      DM(I3, M6) = F0;
      JUMP 0xbe12bf;                    // normal output
.GLOBAL blocked.;
blocked.:
      R0 = 0x0;
      R5 = 0x20;
.GLOBAL wr_bus_loop_5.;
wr_bus_loop_5.:
      DM(I3, M6) = F0;
      R5 = R5 - 1;
      IF NE JUMP 0xbf4a7f;                   // -> wr_bus_loop_5.
      JUMP 0xbe12bf;                    // silent
.bus..end:
      .type bus.,STT_FUNC;
