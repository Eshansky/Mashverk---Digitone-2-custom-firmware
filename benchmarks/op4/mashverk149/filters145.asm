.SECTION/PM seg_pmco;
.GLOBAL filters145.;
filters145.:
      DM(0x200e8aa8) = R9;
      R0 = I0;
      DM(0x200e8aac) = R0;
      R0 = 0x0;
      DM(0x200e8ab0) = R0;
.GLOBAL side.;
side.:
      R0 = DM(0x200e8aac);
      I0 = R0;
      R0 = DM(0x200e8aa8);
      I2 = R0;
      R0 = DM(0x200e8a8c);
      R0 = LSHIFT R0 BY 1;
      R1 = DM(0x200e8ab0);
      R12 = PASS R0;
      R0 = R12 + R1;
      R0 = LSHIFT R0 BY 8;
      R12 = 0x20092400;
      R0 = R12 + R0;
      I3 = R0;
      R7 = DM(2, I2);
      R1 = LSHIFT R1 BY 7;
      R12 = PASS R7;
      R7 = R12 + R1;
      I4 = R7;
      I5 = R7;
      R0 = DM(1, I2);
      R0 = LSHIFT R0 BY 8;
      R1 = DM(6, I0);
      R0 = R0 OR R1;
      R1 = DM(62, I3);
      DM(62, I3) = R0;
      COMP(R0,R1);
      IF NE JUMP 0xbc8256;                   // -> reset.
      R0 = DM(63, I3);
      R1 = DM(0x200e8aa4);
      R0 = R1 - R0;
      R12 = 0x1;
      COMP(R0,R12);
      IF LE JUMP 0xbc8260;                   // -> alive.
.GLOBAL reset.;
reset.:
      I1 = I3;
      R0 = 0x0;
      LCNTR = 62, DO refresh UNTIL LCE;
refresh:
      DM(I1, M6) = F0;
.GLOBAL alive.;
alive.:
      R0 = DM(0x200e8aa4);
      DM(63, I3) = R0;
      R4 = DM(6, I0);
      R12 = 0x7;
      COMP(R4,R12);
      IF EQ JUMP 0xbc84b4;                   // -> peq.
      R12 = 0x3;
      COMP(R4,R12);
      IF EQ JUMP 0xbc8406;                   // -> comb.
      R12 = 0x5;
      COMP(R4,R12);
      IF EQ JUMP 0xbc8406;                   // -> comb.
      R2 = DM(7, I0);
      R12 = 0x7f;
      R2 = R2 AND R12;
      R0 = LSHIFT R2 BY 4;
      R12 = 0x200e7400;
      R0 = R12 + R0;
      I1 = R0;
      R5 = DM(0, I1);
      R6 = DM(8, I0);
      R12 = 0x7f;
      R6 = R6 AND R12;
      R7 = DM(22, I0);
      R7 = R7 AND R12;
      R8 = 0x3f800000;                  // 1.0
      R9 = 0x0;                         // 0.0
      R10 = 0x0;                        // 0.0
      R12 = 0x2;
      COMP(R4,R12);
      IF EQ JUMP 0xbc82fa;                   // -> eq.
      R12 = 0x4;
      COMP(R4,R12);
      IF EQ JUMP 0xbc82dc;                   // -> legacy.
      R12 = 0x0;
      F6 = FLOAT R6 BY R12;
      R12 = 0x3c73d32b;                 // 0.014881889335811138
      F6 = F6 * F12;
      R12 = 0x40000000;                 // 2.0
      F6 = F12 - F6;
      R12 = 0x1;
      COMP(R4,R12);
      IF EQ JUMP 0xbc833f;                   // -> cascade.
      R12 = 0x6;
      COMP(R4,R12);
      IF EQ JUMP 0xbc8324;                   // -> lpg.
      R12 = 0x0;
      F7 = FLOAT R7 BY R12;
      R12 = 0x3c810204;                 // 0.015748031437397003
      F7 = F7 * F12;
      R12 = 0x3f800000;                 // 1.0
      F8 = F12 - F7;
      F10 = F7 - F12;
      R12 = 0x0;                        // 0.0
      F8 = MAX(F8, F12);
      F10 = MAX(F10, F12);
      R12 = 0x3f800000;                 // 1.0
      F9 = F12 - F8;
      F9 = F9 - F10;
      JUMP 0xbc8346;                         // -> coeff.
.GLOBAL legacy.;
legacy.:
      R12 = 0x0;
      F6 = FLOAT R6 BY R12;
      R12 = 0x3c6d5fde;                 // 0.014488188549876213
      F6 = F6 * F12;
      R12 = 0x40000000;                 // 2.0
      F6 = F12 - F6;
      R12 = 0x1;
      COMP(R7,R12);
      IF LT JUMP 0xbc8346;                   // -> coeff.
      IF GT JUMP 0xbc833f;                   // -> cascade.
      R8 = 0x0;                         // 0.0
      R10 = 0x3f800000;                 // 1.0
      JUMP 0xbc8346;                         // -> coeff.
.GLOBAL eq.;
eq.:
      R0 = LSHIFT R6 BY 4;
      R12 = 0x200e0270;
      R0 = R12 + R0;
      I1 = R0;
      R8 = DM(0, I1);
      R0 = LSHIFT R6 BY 4;
      R0 = R12 + R0;
      I1 = R0;
      R10 = DM(1, I1);
      R0 = LSHIFT R7 BY 4;
      R0 = R12 + R0;
      I1 = R0;
      R6 = DM(3, I1);
      F6 = F6 * F10;
      F9 = F8 * F6;
      R10 = 0x3f800000;                 // 1.0
      R8 = 0x3f800000;                  // 1.0
      JUMP 0xbc8346;                         // -> coeff.
.GLOBAL lpg.;
lpg.:
      R12 = 0x0;
      F7 = FLOAT R7 BY R12;
      R12 = 0x3bb49c6c;                 // 0.005511811003088951
      F7 = F7 * F12;
      F6 = F6 + F7;
      R12 = 0x0;
      F2 = FLOAT R2 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F2 = F2 * F12;
      F8 = F2 * F2;
      R12 = 0x3d23d70a;                 // 0.03999999910593033
      F8 = MAX(F8, F12);
      JUMP 0xbc8346;                         // -> coeff.
.GLOBAL cascade.;
cascade.:
      R8 = 0x3f800000;                  // 1.0
      R9 = 0x0;                         // 0.0
      R10 = 0x0;                        // 0.0
.GLOBAL coeff.;
coeff.:
      R12 = 0x2;
      COMP(R4,R12);
      IF NE JUMP 0xbc834d;                   // -> normal.
      F9 = F9 + F6;
.GLOBAL normal.;
normal.:
      F2 = F5 + F6;
      F2 = F2 * F5;
      R12 = 0x3f800000;                 // 1.0
      F2 = F2 + F12;
      F11 = RECIPS F2;
      F3 = F2 * F11;
      R12 = 0x40000000;                 // 2.0
      F3 = F12 - F3;
      F3 = F3 * F11;
      F2 = F6 * F10;
      F9 = F9 - F2;
      F8 = F8 - F10;
      F7 = F3 * F5;
      F5 = F5 + F5;
      R14 = 0x40800000;                 // 4.0
      R0 = DM(0, I3);
      R1 = DM(1, I3);
      R15 = 0x3f000000;                 // 0.5
      LCNTR = 32, DO svend UNTIL LCE;
      R2 = DM(I4, M6);
      F11 = F2 - F1;
      F12 = F0 * F3;
      F11 = F11 * F7;
      F11 = F11 + F12;
      F12 = F11 + F11;
      F0 = F12 - F0;
      F12 = F5 * F11;
      F1 = F1 + F12;
      F12 = F12 * F15;
      F12 = F1 - F12;
      F12 = F12 * F8;
      F11 = F11 * F9;
      F2 = F2 * F10;
      F2 = F2 + F12;
      F2 = F2 + F11;
      F2 = CLIP F2 BY F14;
svend:
      DM(I5, M6) = F2;
      DM(0, I3) = R0;
      DM(1, I3) = R1;
      R12 = 0x1;
      COMP(R4,R12);
      IF EQ JUMP 0xbc83c3;                   // -> second.
      R12 = 0x4;
      COMP(R4,R12);
      IF NE JUMP 0xbc8749;                   // -> done.
      R4 = DM(22, I0);
      R12 = 0x7f;
      R4 = R4 AND R12;
      R12 = 0x2;
      COMP(R4,R12);
      IF LT JUMP 0xbc8749;                   // -> done.
.GLOBAL second.;
second.:
      R0 = DM(2, I3);
      R1 = DM(3, I3);
      I4 = I5;
      R0 = I4;
      R12 = -0x80;
      R0 = R12 + R0;
      I4 = R0;
      R0 = DM(2, I3);
      I5 = I4;
      LCNTR = 32, DO sv4end UNTIL LCE;
      R2 = DM(I4, M6);
      F11 = F2 - F1;
      F12 = F0 * F3;
      F11 = F11 * F7;
      F11 = F11 + F12;
      F12 = F11 + F11;
      F0 = F12 - F0;
      F12 = F5 * F11;
      F1 = F1 + F12;
      F12 = F12 * F15;
      F12 = F1 - F12;
      F12 = CLIP F12 BY F14;
sv4end:
      DM(I5, M6) = F12;
      DM(2, I3) = R0;
      DM(3, I3) = R1;
      JUMP 0xbc8749;                         // -> done.
.GLOBAL comb.;
comb.:
      R2 = DM(0x200e8a8c);
      R2 = LSHIFT R2 BY 1;
      R1 = DM(0x200e8ab0);
      R12 = PASS R2;
      R2 = R12 + R1;
      R2 = LSHIFT R2 BY 12;
      R12 = 0x20088400;
      R2 = R12 + R2;
      R1 = DM(7, I0);
      R12 = 0x7f;
      R1 = R1 AND R12;
      R0 = LSHIFT R1 BY 4;
      R12 = 0x20094800;
      R0 = R12 + R0;
      I1 = R0;
      R7 = DM(0, I1);
      R6 = DM(8, I0);
      R12 = 0x7f;
      R6 = R6 AND R12;
      R12 = 0x0;
      F6 = FLOAT R6 BY R12;
      R12 = 0x3bfe2540;                 // 0.007755905389785767
      F6 = F6 * F12;
      R12 = 0x3;
      COMP(R4,R12);
      IF NE JUMP 0xbc8442;                   // -> positive.
      R12 = -0x40800000;                // -1.0
      F6 = F6 * F12;
.GLOBAL positive.;
positive.:
      R1 = DM(22, I0);
      R12 = 0x7f;
      R1 = R1 AND R12;
      R0 = LSHIFT R1 BY 4;
      R12 = 0x20094800;
      R0 = R12 + R0;
      I1 = R0;
      R5 = DM(1, I1);
      R0 = DM(0, I3);
      R1 = DM(1, I3);
      R3 = DM(2, I3);
      R8 = 0xffc;
      R9 = 0x40400000;                  // 3.0
      R10 = 0x1000;
      LCNTR = 32, DO combend UNTIL LCE;
      R11 = R0 - R7;
      R11 = R11 AND R8;
      R11 = R11 + R2;
      I1 = R11;
      R11 = DM(0, I1);
      COMP(R1,R7);
      IF LT R11 = R11 - R11;
      F11 = F11 - F3;
      F11 = F11 * F5;
      F3 = F3 + F11;
      R4 = DM(I4, M6);
      F11 = F3 * F6;
      F4 = F4 + F11;
      F4 = CLIP F4 BY F9;
      R12 = PASS R0;
      R11 = R12 + R2;
      I1 = R11;
      DM(0, I1) = R4;
      R12 = 0x4;
      R0 = R12 + R0;
      R0 = R0 AND R8;
      R1 = R12 + R1;
      R1 = MIN(R1, R10);
combend:
      DM(I5, M6) = F4;
      DM(0, I3) = R0;
      DM(1, I3) = R1;
      DM(2, I3) = R3;
      JUMP 0xbc8749;                         // -> done.
.GLOBAL peq.;
peq.:
      R11 = DM(7, I3);
      R12 = 0x2;
      COMP(R11, R12);
      IF EQ JUMP 0xbc84cc;                   // -> wr_filters145_else_1.
      R4 = 0x0;
      DM(0, I3) = R4;
      DM(1, I3) = R4;
      DM(2, I3) = R4;
      DM(3, I3) = R4;
      DM(4, I3) = R4;
      DM(7, I3) = R4;
      R11 = 0x0;
.GLOBAL wr_filters145_else_1.;
wr_filters145_else_1.:
      R6 = DM(2, I0);
      R6 = LSHIFT R6 BY -8;
      R12 = 0x7f;
      R6 = R6 AND R12;
      R6 = LSHIFT R6 BY 8;
      R6 = LSHIFT R6 BY -8;
      R6 = MIN(R6, R12);
      R6 = LSHIFT R6 BY 4;
      R12 = 0x200e0270;
      R6 = R12 + R6;
      I1 = R6;
      R5 = DM(0, I1);
      R6 = DM(1, I1);
      R11 = PASS R11;
      IF EQ JUMP 0xbc8501;                   // -> wr_filters145_else_2.
      R4 = DM(8, I3);
      F5 = F5 - F4;
      R12 = 0x3e800000;                 // 0.25
      F5 = F5 * F12;
      F5 = F5 + F4;
      F4 = F5 * F5;
      R12 = 0x2edbe6ff;                 // 1.000000013351432e-10
      COMP(F4, F12);
      IF GE JUMP 0xbc8501;                   // -> wr_filters145_else_3.
      R5 = 0x0;
.GLOBAL wr_filters145_else_3.;
wr_filters145_else_3.:
.GLOBAL wr_filters145_else_2.;
wr_filters145_else_2.:
      DM(8, I3) = R5;
      R11 = PASS R11;
      IF EQ JUMP 0xbc850f;                   // -> wr_filters145_else_4.
      R4 = DM(11, I3);
      F6 = F6 - F4;
      R12 = 0x3e800000;                 // 0.25
      F6 = F6 * F12;
      F6 = F6 + F4;
.GLOBAL wr_filters145_else_4.;
wr_filters145_else_4.:
      DM(11, I3) = R6;
      R6 = DM(8, I0);
      R6 = LSHIFT R6 BY -8;
      R12 = 0x7f;
      R6 = R6 AND R12;
      R6 = LSHIFT R6 BY 8;
      R6 = LSHIFT R6 BY -8;
      R6 = MIN(R6, R12);
      R6 = LSHIFT R6 BY 4;
      R12 = 0x200e0270;
      R6 = R12 + R6;
      I1 = R6;
      R5 = DM(0, I1);
      R6 = DM(1, I1);
      R11 = PASS R11;
      IF EQ JUMP 0xbc8546;                   // -> wr_filters145_else_5.
      R4 = DM(9, I3);
      F5 = F5 - F4;
      R12 = 0x3e800000;                 // 0.25
      F5 = F5 * F12;
      F5 = F5 + F4;
      F4 = F5 * F5;
      R12 = 0x2edbe6ff;                 // 1.000000013351432e-10
      COMP(F4, F12);
      IF GE JUMP 0xbc8546;                   // -> wr_filters145_else_6.
      R5 = 0x0;
.GLOBAL wr_filters145_else_6.;
wr_filters145_else_6.:
.GLOBAL wr_filters145_else_5.;
wr_filters145_else_5.:
      DM(9, I3) = R5;
      R11 = PASS R11;
      IF EQ JUMP 0xbc8554;                   // -> wr_filters145_else_7.
      R4 = DM(12, I3);
      F6 = F6 - F4;
      R12 = 0x3e800000;                 // 0.25
      F6 = F6 * F12;
      F6 = F6 + F4;
.GLOBAL wr_filters145_else_7.;
wr_filters145_else_7.:
      DM(12, I3) = R6;
      R6 = DM(23, I0);
      R6 = LSHIFT R6 BY -8;
      R12 = 0x7f;
      R6 = R6 AND R12;
      R6 = LSHIFT R6 BY 8;
      R6 = LSHIFT R6 BY -8;
      R6 = MIN(R6, R12);
      R6 = LSHIFT R6 BY 4;
      R12 = 0x200e0270;
      R6 = R12 + R6;
      I1 = R6;
      R5 = DM(0, I1);
      R6 = DM(1, I1);
      R11 = PASS R11;
      IF EQ JUMP 0xbc858b;                   // -> wr_filters145_else_8.
      R4 = DM(10, I3);
      F5 = F5 - F4;
      R12 = 0x3e800000;                 // 0.25
      F5 = F5 * F12;
      F5 = F5 + F4;
      F4 = F5 * F5;
      R12 = 0x2edbe6ff;                 // 1.000000013351432e-10
      COMP(F4, F12);
      IF GE JUMP 0xbc858b;                   // -> wr_filters145_else_9.
      R5 = 0x0;
.GLOBAL wr_filters145_else_9.;
wr_filters145_else_9.:
.GLOBAL wr_filters145_else_8.;
wr_filters145_else_8.:
      DM(10, I3) = R5;
      R11 = PASS R11;
      IF EQ JUMP 0xbc8599;                   // -> wr_filters145_else_10.
      R4 = DM(13, I3);
      F6 = F6 - F4;
      R12 = 0x3e800000;                 // 0.25
      F6 = F6 * F12;
      F6 = F6 + F4;
.GLOBAL wr_filters145_else_10.;
wr_filters145_else_10.:
      DM(13, I3) = R6;
      R4 = DM(8, I3);
      R5 = DM(9, I3);
      R4 = R4 OR R5;
      R5 = DM(10, I3);
      R4 = R4 OR R5;
      R4 = PASS R4;
      IF NE JUMP 0xbc85b8;                   // -> wr_filters145_else_11.
      R4 = 0x0;
      DM(0, I3) = R4;
      DM(1, I3) = R4;
      DM(2, I3) = R4;
      DM(3, I3) = R4;
      DM(4, I3) = R4;
      DM(7, I3) = R4;
      JUMP 0xbc8749;                         // -> done.
.GLOBAL wr_filters145_else_11.;
wr_filters145_else_11.:
      R4 = 0x2;
      DM(7, I3) = R4;
      R6 = DM(22, I0);
      R12 = 0x7f;
      R6 = R6 AND R12;
      R6 = LSHIFT R6 BY 8;
      R6 = LSHIFT R6 BY -8;
      R6 = MIN(R6, R12);
      R6 = LSHIFT R6 BY 4;
      R12 = 0x200e0270;
      R6 = R12 + R6;
      I1 = R6;
      R5 = DM(2, I1);
      R11 = PASS R11;
      IF EQ JUMP 0xbc85e1;                   // -> wr_filters145_else_12.
      R4 = DM(14, I3);
      F5 = F5 - F4;
      R12 = 0x3e800000;                 // 0.25
      F5 = F5 * F12;
      F5 = F5 + F4;
.GLOBAL wr_filters145_else_12.;
wr_filters145_else_12.:
      DM(14, I3) = R5;
      R2 = DM(11, I3);
      F2 = F2 * F5;
      R12 = 0x3f800000;                 // 1.0
      F5 = F2 + F12;
      F11 = RECIPS F5;
      F3 = F5 * F11;
      R12 = 0x40000000;                 // 2.0
      F3 = F12 - F3;
      F3 = F3 * F11;
      F3 = F3 * F2;
      DM(19, I3) = R3;
      R6 = DM(3, I0);
      R6 = LSHIFT R6 BY -8;
      R12 = 0x7f;
      R6 = R6 AND R12;
      R6 = LSHIFT R6 BY 8;
      R6 = LSHIFT R6 BY -8;
      R6 = MIN(R6, R12);
      R6 = LSHIFT R6 BY 4;
      R12 = 0x200e0270;
      R6 = R12 + R6;
      I1 = R6;
      R5 = DM(2, I1);
      R11 = PASS R11;
      IF EQ JUMP 0xbc8620;                   // -> wr_filters145_else_13.
      R4 = DM(15, I3);
      F5 = F5 - F4;
      R12 = 0x3e800000;                 // 0.25
      F5 = F5 * F12;
      F5 = F5 + F4;
.GLOBAL wr_filters145_else_13.;
wr_filters145_else_13.:
      DM(15, I3) = R5;
      R2 = DM(12, I3);
      R6 = DM(22, I0);
      R6 = LSHIFT R6 BY -8;
      R12 = 0x7f;
      R6 = R6 AND R12;
      R6 = LSHIFT R6 BY 8;
      R6 = LSHIFT R6 BY -8;
      R6 = MIN(R6, R12);
      R6 = LSHIFT R6 BY 4;
      R12 = 0x200e0270;
      R6 = R12 + R6;
      I1 = R6;
      R6 = DM(3, I1);
      R11 = PASS R11;
      IF EQ JUMP 0xbc864c;                   // -> wr_filters145_else_14.
      R4 = DM(17, I3);
      F6 = F6 - F4;
      R12 = 0x3e800000;                 // 0.25
      F6 = F6 * F12;
      F6 = F6 + F4;
.GLOBAL wr_filters145_else_14.;
wr_filters145_else_14.:
      DM(17, I3) = R6;
      F2 = F2 * F6;
      F3 = F5 + F2;
      F3 = F3 * F5;
      R12 = 0x3f800000;                 // 1.0
      F3 = F3 + F12;
      F11 = RECIPS F3;
      F6 = F3 * F11;
      R12 = 0x40000000;                 // 2.0
      F6 = F12 - F6;
      F6 = F6 * F11;
      R4 = DM(9, I3);
      F4 = F4 * F2;
      F3 = F5 * F6;
      F5 = F5 + F5;
      DM(20, I3) = R6;
      DM(21, I3) = R3;
      DM(22, I3) = R5;
      DM(23, I3) = R4;
      R6 = DM(7, I0);
      R12 = 0x7f;
      R6 = R6 AND R12;
      R6 = LSHIFT R6 BY 8;
      R6 = LSHIFT R6 BY -8;
      R6 = MIN(R6, R12);
      R6 = LSHIFT R6 BY 4;
      R12 = 0x200e0270;
      R6 = R12 + R6;
      I1 = R6;
      R5 = DM(2, I1);
      R11 = PASS R11;
      IF EQ JUMP 0xbc8693;                   // -> wr_filters145_else_15.
      R4 = DM(16, I3);
      F5 = F5 - F4;
      R12 = 0x3e800000;                 // 0.25
      F5 = F5 * F12;
      F5 = F5 + F4;
.GLOBAL wr_filters145_else_15.;
wr_filters145_else_15.:
      DM(16, I3) = R5;
      R2 = DM(13, I3);
      R6 = DM(8, I0);
      R12 = 0x7f;
      R6 = R6 AND R12;
      R6 = LSHIFT R6 BY 8;
      R6 = LSHIFT R6 BY -8;
      R6 = MIN(R6, R12);
      R6 = LSHIFT R6 BY 4;
      R12 = 0x200e0270;
      R6 = R12 + R6;
      I1 = R6;
      R6 = DM(3, I1);
      R11 = PASS R11;
      IF EQ JUMP 0xbc86bc;                   // -> wr_filters145_else_16.
      R4 = DM(18, I3);
      F6 = F6 - F4;
      R12 = 0x3e800000;                 // 0.25
      F6 = F6 * F12;
      F6 = F6 + F4;
.GLOBAL wr_filters145_else_16.;
wr_filters145_else_16.:
      DM(18, I3) = R6;
      F2 = F2 * F6;
      F3 = F5 + F2;
      F3 = F3 * F5;
      R12 = 0x3f800000;                 // 1.0
      F3 = F3 + F12;
      F11 = RECIPS F3;
      F6 = F3 * F11;
      R12 = 0x40000000;                 // 2.0
      F6 = F12 - F6;
      F6 = F6 * F11;
      R4 = DM(10, I3);
      F4 = F4 * F2;
      F3 = F5 * F6;
      F5 = F5 + F5;
      DM(24, I3) = R6;
      DM(25, I3) = R3;
      DM(26, I3) = R5;
      DM(27, I3) = R4;
      R0 = DM(0, I3);
      R1 = DM(1, I3);
      R2 = DM(2, I3);
      R3 = DM(3, I3);
      R4 = DM(4, I3);
      DM(6, I3) = R9;
      R9 = DM(19, I3);
      R10 = DM(8, I3);
      R15 = 0xff;
      R12 = -0x40800000;                // -1.0
      R14 = 0x3f800000;                 // 1.0
      R13 = 0x20;
.GLOBAL wr_filters145_loop_17.;
wr_filters145_loop_17.:
      R5 = DM(I4, M6);
      R6 = LSHIFT R5 BY -23;
      R6 = R6 AND R15;
      COMP(R6, R15);
      IF NE JUMP 0xbc8703;                   // -> wr_filters145_else_18.
      R5 = 0x0;
.GLOBAL wr_filters145_else_18.;
wr_filters145_else_18.:
      F6 = F5 - F0;
      F6 = F6 * F9;
      F7 = F0 + F6;
      F0 = F7 + F6;
      F7 = F7 * F10;
      F5 = F5 + F7;
      F6 = F5 - F2, R7 = DM(20, I3);
      F7 = F1 * F7, R8 = DM(21, I3);
      F6 = F6 * F8, R8 = DM(22, I3);
      F6 = F6 + F7, R11 = DM(23, I3);
      F7 = F6 + F6;
      F1 = F7 - F1;
      F8 = F8 * F6;
      F2 = F2 + F8;
      F11 = F11 * F6;
      F5 = F5 + F11;
      F6 = F5 - F4, R7 = DM(24, I3);
      F7 = F3 * F7, R8 = DM(25, I3);
      F6 = F6 * F8, R8 = DM(26, I3);
      F6 = F6 + F7, R11 = DM(27, I3);
      F7 = F6 + F6;
      F3 = F7 - F3;
      F8 = F8 * F6;
      F4 = F4 + F8;
      F11 = F11 * F6;
      F5 = F5 + F11;
      F5 = MAX(F5, F12);
      F5 = MIN(F5, F14);
      DM(I5, M6) = F5;
      R13 = R13 - 1;
      IF NE JUMP 0xbc86f8;                   // -> wr_filters145_loop_17.
      DM(0, I3) = R0;
      DM(1, I3) = R1;
      DM(2, I3) = R2;
      DM(3, I3) = R3;
      DM(4, I3) = R4;
      R9 = DM(6, I3);
.GLOBAL done.;
done.:
      R0 = DM(0x200e8ab0);
      R0 = R0 + 1;
      DM(0x200e8ab0) = R0;
      R12 = 0x2;
      COMP(R0,R12);
      IF LT JUMP 0xbc820d;                   // -> side.
      R9 = DM(0x200e8aa8);
      I2 = R9;
      R0 = DM(0x200e8aac);
      I0 = R0;
      R7 = DM(2, I2);
      JUMP 0xbf65c6;                    // post
.filters145..end:
      .type filters145.,STT_FUNC;
