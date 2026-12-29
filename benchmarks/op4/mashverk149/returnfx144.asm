.SECTION/PM seg_pmco;
.GLOBAL returnfx144.;
returnfx144.:
      JUMP 0xbd6e46;                         // -> start.
      JUMP 0xbd6e36;                         // -> sharedreturn.
.GLOBAL sharedreturn.;
sharedreturn.:
      R9 = DM(0x200e8a90);
      R9 = PASS R9;
      IF EQ JUMP 0xbd6e40;                   // -> wr_returnfx144_else_1.
      JUMP 0xbd7829;                         // -> endfx.
.GLOBAL wr_returnfx144_else_1.;
wr_returnfx144_else_1.:
      R9 = DM(0x200d3634);
      JUMP 0xbed4d6;                    // voice
.GLOBAL start.;
start.:
      R0 = 0x1;
      DM(0x200e8a90) = R0;
      R0 = 0x0;
      DM(0x200e8a9c) = R0;
.GLOBAL channel.;
channel.:
      R9 = DM(0x200e8a8c);
      R9 = LSHIFT R9 BY 1;
      R1 = DM(0x200e8a9c);
      R9 = R9 + R1;
      R0 = LSHIFT R9 BY 8;
      R12 = 0x200e5500;
      R0 = R12 + R0;
      I2 = R0;
      R0 = DM(0x200e8a94);
      I3 = R0;
      R7 = DM(2, I3);
      R1 = LSHIFT R1 BY 7;
      R12 = PASS R7;
      R7 = R12 + R1;
      I4 = R7;
      I5 = R7;
      R0 = DM(27, I3);
      R1 = DM(60, I2);
      DM(60, I2) = R0;
      COMP(R0,R1);
      IF NE JUMP 0xbd6e89;                   // -> reset.
      R0 = DM(0x200e8aa4);
      R1 = DM(61, I2);
      R1 = R1 + 1;
      COMP(R0,R1);
      IF EQ JUMP 0xbd6e9a;                   // -> keep.
.GLOBAL reset.;
reset.:
      I1 = I2;
      R0 = 0x0;
      LCNTR = 56, DO resetend UNTIL LCE;
resetend:
      DM(I1, M6) = F0;
      R12 = 0x1dc25101;
      R0 = R12 + R9;
      DM(29, I2) = R0;
.GLOBAL keep.;
keep.:
      R0 = DM(0x200e8aa4);
      DM(61, I2) = R0;
      R7 = DM(28, I3);
      R12 = 0x1;
      COMP(R7,R12);
      IF EQ JUMP 0xbd6f17;                   // -> shift.
      R0 = DM(11, I3);
      DM(11, I2) = R0;
      R0 = DM(12, I3);
      DM(12, I2) = R0;
      R0 = DM(13, I3);
      DM(13, I2) = R0;
      R0 = DM(14, I3);
      DM(14, I2) = R0;
      R0 = DM(15, I3);
      DM(15, I2) = R0;
      R0 = DM(16, I3);
      DM(16, I2) = R0;
      R0 = DM(17, I3);
      DM(17, I2) = R0;
      R0 = DM(18, I3);
      DM(18, I2) = R0;
      R0 = DM(31, I3);
      R12 = 0xff;
      R0 = R0 AND R12;
      DM(11, I2) = R0;
      R0 = LSHIFT R9 BY 18;
      R12 = -0x7b000000;
      R0 = R12 + R0;
      DM(30, I2) = R0;
      R4 = DM(18, I2);
      R4 = PASS R4;
      IF NE JUMP 0xbd6ee1;                   // -> wr_returnfx144_else_2.
      JUMP 0xbd6f10;                         // -> off.
.GLOBAL wr_returnfx144_else_2.;
wr_returnfx144_else_2.:
      R12 = 0x0;
      F4 = FLOAT R4 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F4 = F4 * F12;
      DM(20, I2) = R4;
      R8 = DM(19, I2);
      F14 = F4 - F8;
      R12 = 0x3d000000;                 // 0.03125
      F14 = F14 * F12;
      DM(21, I2) = R14;
      R12 = 0x4;
      COMP(R7,R12);
      IF EQ JUMP 0xbd4000;              // reuse insert
      R12 = 0x6;
      COMP(R7,R12);
      IF EQ JUMP 0xbce200;              // reuse insert
      R12 = 0x7;
      COMP(R7,R12);
      IF EQ JUMP 0xbcea00;              // reuse insert
      R12 = 0x2;
      COMP(R7,R12);
      IF EQ JUMP 0xbd7111;                   // -> tape.
      JUMP 0xbd7562;                         // -> capture.
.GLOBAL off.;
off.:
      R0 = 0x0;
      DM(60, I2) = R0;
      JUMP 0xbd782d;                         // -> side.
.GLOBAL shift.;
shift.:
      R1 = DM(31, I3);
      R12 = 0x7f;
      R2 = R1 AND R12;
      R4 = LSHIFT R1 BY -8;
      R4 = R4 AND R12;
      R11 = DM(15, I2);
      R12 = 0x3f;
      COMP(R2,R12);
      IF EQ JUMP 0xbd6f10;                   // -> off.
      R12 = 0x7f;
      COMP(R2,R12);
      IF EQ JUMP 0xbd6f10;                   // -> off.
      DM(0x200e5d28) = R1;
      DM(0x200e5d2c) = R4;
      DM(0x200e5d30) = R9;
      DM(0x200e5d34) = R11;
      R0 = 0x200e5d40;
      I1 = R0;
      R0 = DM(0, I2);
      R1 = DM(2, I2);
      R2 = DM(4, I2);
      R3 = DM(6, I2);
      R4 = DM(8, I2);
      R5 = DM(10, I2);
      R11 = PASS R11;
      IF NE JUMP 0xbd6f5c;                   // -> wr_returnfx144_else_3.
      R0 = 0x0;
      R1 = 0x0;
      R2 = 0x0;
      R3 = 0x0;
      R4 = 0x0;
      R5 = 0x0;
.GLOBAL wr_returnfx144_else_3.;
wr_returnfx144_else_3.:
      R9 = -0x40805628;                 // -0.998685359954834
      R10 = -0x4082e516;                // -0.9886919260025024
      R11 = -0x408dbf2e;                // -0.9463015794754028
      R12 = -0x40bb6398;                // -0.7680115699768066
      R13 = -0x41949e5b;                // -0.2298646718263626
      R14 = 0x3f08ab88;                 // 0.533867359161377
      R15 = 0x7f800000;
      LCNTR = 32, DO phaseend0 UNTIL LCE;
      R6 = DM(I4,M6);
      R7 = R6 AND R15;
      COMP(R7,R15);
      IF EQ R6 = R6 - R6;
      F7 = F6 * F9;
      F7 = F7 + F0;
      F8 = F7 * F9;
      F0 = F6 - F8;
      F6 = F7 * F10;
      F6 = F6 + F1;
      F8 = F6 * F10;
      F1 = F7 - F8;
      F7 = F6 * F11;
      F7 = F7 + F2;
      F8 = F7 * F11;
      F2 = F6 - F8;
      F6 = F7 * F12;
      F6 = F6 + F3;
      F8 = F6 * F12;
      F3 = F7 - F8;
      F7 = F6 * F13;
      F7 = F7 + F4;
      F8 = F7 * F13;
      F4 = F6 - F8;
      F6 = F7 * F14;
      F6 = F6 + F5;
      F8 = F6 * F14;
      F5 = F7 - F8;
phaseend0:
      DM(I1, M6) = F6;
      DM(0, I2) = R0;
      DM(2, I2) = R1;
      DM(4, I2) = R2;
      DM(6, I2) = R3;
      DM(8, I2) = R4;
      DM(10, I2) = R5;
      I4 = I5;
      R0 = 0x200e5d40;
      I1 = R0;
      R1 = DM(0x200e5d28);
      R4 = DM(0x200e5d2c);
      R9 = DM(0x200e5d30);
      R11 = DM(0x200e5d34);
      R12 = 0xff;
      R0 = R1 AND R12;
      R0 = LSHIFT R0 BY 3;
      R12 = 0x200d2900;
      R0 = R12 + R0;
      I0 = R0;
      R10 = DM(0, I0);
      R13 = DM(1, I0);
      R0 = 0x0;
      F4 = FLOAT R4 BY R0;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F4 = F4 * F12;
      R6 = DM(12, I2);
      R7 = DM(13, I2);
      R8 = DM(14, I2);
      R11 = PASS R11;
      IF NE JUMP 0xbd7025;                   // -> wr_returnfx144_else_4.
      R6 = 0x3f800000;                  // 1.0
      R7 = 0x0;
      R8 = 0x0;
      R0 = DM(0x25c4ac);
      R0 = LSHIFT R0 BY -16;
      R2 = 0x1;
      R2 = LSHIFT R2 BY R9;
      R0 = R0 AND R2;
      R0 = PASS R0;
      IF EQ JUMP 0xbd7025;                   // -> wr_returnfx144_else_5.
      R8 = PASS R4;
.GLOBAL wr_returnfx144_else_5.;
wr_returnfx144_else_5.:
.GLOBAL wr_returnfx144_else_4.;
wr_returnfx144_else_4.:
      DM(14, I2) = R4;
      F14 = F4 - F8;
      R12 = 0x3d000000;                 // 0.03125
      F14 = F14 * F12;
      R0 = DM(1, I2);
      R1 = DM(3, I2);
      R2 = DM(5, I2);
      R3 = DM(7, I2);
      R4 = DM(9, I2);
      R5 = DM(11, I2);
      R11 = PASS R11;
      IF NE JUMP 0xbd7049;                   // -> wr_returnfx144_else_6.
      R0 = 0x0;
      R1 = 0x0;
      R2 = 0x0;
      R3 = 0x0;
      R4 = 0x0;
      R5 = 0x0;
.GLOBAL wr_returnfx144_else_6.;
wr_returnfx144_else_6.:
      R9 = PASS R6;
      R15 = PASS R7;
      R11 = PASS R8;
      LCNTR = 32, DO shiftend UNTIL LCE;
      R6 = DM(I4,M6);
      R12 = 0x7f800000;
      R7 = R6 AND R12;
      COMP(R7,R12);
      IF EQ R6 = R6 - R6;
      I0 = R6;
      R12 = -0x408139cc;                // -0.9952118396759033
      F7 = F6 * F12;
      F7 = F7 + F0;
      F8 = F7 * F12;
      F0 = F6 - F8;
      R12 = -0x4086605c;                // -0.9750921726226807
      F6 = F7 * F12;
      F6 = F6 + F1;
      F8 = F6 * F12;
      F1 = F7 - F8;
      R12 = -0x409d1091;                // -0.8864659667015076
      F7 = F6 * F12;
      F7 = F7 + F2;
      F8 = F7 * F12;
      F2 = F6 - F8;
      R12 = -0x40f1ef8e;                // -0.5549384355545044
      F6 = F7 * F12;
      F6 = F6 + F3;
      F8 = F6 * F12;
      F3 = F7 - F8;
      R12 = 0x3e26a971;                 // 0.16275574266910553
      F7 = F6 * F12;
      F7 = F7 + F4;
      F8 = F7 * F12;
      F4 = F6 - F8;
      R12 = 0x3f58a21d;                 // 0.8462236523628235
      F6 = F7 * F12;
      F6 = F6 + F5;
      F8 = F6 * F12;
      F5 = F7 - F8, R7 = DM(I1,M6);
      F7 = F7 * F15;
      F6 = F6 * F9;
      F6 = F6 - F7;
      R8 = I0;
      F11 = F11 + F14;
      F6 = F6 - F8;
      F6 = F6 * F11;
      F6 = F6 + F8;
      F7 = F9 * F10, DM(I5,M6) = R6;
      F6 = F15 * F13;
      F8 = F9 * F13;
      F15 = F15 * F10;
      F9 = F7 - F6;
shiftend:
      F15 = F15 + F8;
      DM(1, I2) = R0;
      DM(3, I2) = R1;
      DM(5, I2) = R2;
      DM(7, I2) = R3;
      DM(9, I2) = R4;
      DM(11, I2) = R5;
      R6 = PASS R9;
      R7 = PASS R15;
      R9 = DM(0x200e5d30);
      F0 = F6 * F6;
      F1 = F7 * F7;
      F0 = F0 + F1;
      R12 = 0x3f000000;                 // 0.5
      F0 = F0 * F12;
      R12 = 0x3fc00000;                 // 1.5
      F0 = F12 - F0;
      F6 = F6 * F0;
      F7 = F7 * F0;
      DM(12, I2) = R6;
      DM(13, I2) = R7;
      R0 = DM(14, I2);
      DM(15, I2) = R0;
      JUMP 0xbd782d;                         // -> side.
.GLOBAL tape.;
tape.:
      R0 = DM(31, I2);
      R0 = PASS R0;
      IF NE JUMP 0xbd7158;                   // -> wr_returnfx144_else_7.
      R0 = DM(14, I2);
      R12 = 0x0;
      F0 = FLOAT R0 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F0 = F0 * F12;
      DM(39, I2) = R0;
      R0 = DM(13, I2);
      R12 = 0x0;
      F0 = FLOAT R0 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F0 = F0 * F12;
      DM(40, I2) = R0;
      R0 = DM(15, I2);
      R12 = 0x0;
      F0 = FLOAT R0 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F0 = F0 * F12;
      DM(41, I2) = R0;
      R0 = DM(16, I2);
      R12 = 0x0;
      F0 = FLOAT R0 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F0 = F0 * F12;
      DM(42, I2) = R0;
      R0 = DM(17, I2);
      R12 = 0x40;
      R0 = R12 - R0;
      R12 = -0x6;
      F0 = FLOAT R0 BY R12;
      DM(38, I2) = R0;
      R0 = 0x3f800000;                  // 1.0
      DM(44, I2) = R0;
.GLOBAL wr_returnfx144_else_7.;
wr_returnfx144_else_7.:
      R7 = 0x0;
      R0 = DM(29, I2);
      R12 = 0x19660d;
      R0 = R0 * R12 (SSI);
      R12 = 0x3c6ef35f;
      R0 = R12 + R0;
      DM(29, I2) = R0;
      R12 = -0x1f;
      F0 = FLOAT R0 BY R12;
      R13 = DM(34, I2);
      F0 = F0 - F13;
      R12 = 0x3bc49ba6;                 // 0.006000000052154064
      F0 = F0 * F12;
      F0 = F0 + F13;
      DM(34, I2) = R0;
      R12 = 0x40a00000;                 // 5.0
      F0 = F0 * F12;
      R12 = -0x4128f5c3;                // -0.41999998688697815
      F0 = MAX(F0, F12);
      R12 = 0x3ed70a3d;                 // 0.41999998688697815
      F0 = MIN(F0, F12);
      R12 = 0x3f800000;                 // 1.0
      F0 = F0 + F12;
      R12 = 0x49a446e3;                 // 1345756.375
      F0 = F0 * F12;
      R0 = TRUNC F0;
      R12 = DM(24, I2);
      R0 = R12 + R0;
      DM(24, I2) = R0;
      R12 = -0x1f;
      F0 = FLOAT R0 BY R12;
      R12 = 0x7fffffff;
      R0 = R0 AND R12;
      R12 = -0x40000000;                // -2.0
      F1 = F0 * F12;
      R12 = 0x40400000;                 // 3.0
      F1 = F1 + F12;
      F0 = F0 * F0;
      F0 = F0 * F1;
      R1 = DM(11, I2);
      R12 = 0x0;
      F1 = FLOAT R1 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F1 = F1 * F12;
      F1 = F1 * F1;
      R12 = 0x42b00000;                 // 88.0
      F1 = F1 * F12;
      F0 = F0 * F1;
      F7 = F7 + F0;
      R0 = DM(29, I2);
      R12 = 0x19660d;
      R0 = R0 * R12 (SSI);
      R12 = 0x3c6ef35f;
      R0 = R12 + R0;
      DM(29, I2) = R0;
      R12 = -0x1f;
      F0 = FLOAT R0 BY R12;
      R13 = DM(35, I2);
      F0 = F0 - F13;
      R12 = 0x3d54fdf4;                 // 0.052000001072883606
      F0 = F0 * F12;
      F0 = F0 + F13;
      DM(35, I2) = R0;
      R12 = 0x40066666;                 // 2.0999999046325684
      F0 = F0 * F12;
      R12 = -0x4128f5c3;                // -0.41999998688697815
      F0 = MAX(F0, F12);
      R12 = 0x3ed70a3d;                 // 0.41999998688697815
      F0 = MIN(F0, F12);
      R12 = 0x3f800000;                 // 1.0
      F0 = F0 + F12;
      R12 = 0x4bab0c89;                 // 22419730.0
      F0 = F0 * F12;
      R0 = TRUNC F0;
      R12 = DM(25, I2);
      R0 = R12 + R0;
      DM(25, I2) = R0;
      R12 = -0x1f;
      F0 = FLOAT R0 BY R12;
      R12 = 0x7fffffff;
      R0 = R0 AND R12;
      R12 = -0x40000000;                // -2.0
      F1 = F0 * F12;
      R12 = 0x40400000;                 // 3.0
      F1 = F1 + F12;
      F0 = F0 * F0;
      F0 = F0 * F1;
      R1 = DM(12, I2);
      R12 = 0x0;
      F1 = FLOAT R1 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F1 = F1 * F12;
      F1 = F1 * F1;
      R12 = 0x40c00000;                 // 6.0
      F1 = F1 * F12;
      F0 = F0 * F1;
      F7 = F7 + F0;
      R6 = DM(23, I2);
      R0 = DM(31, I2);
      R12 = 0x0;
      F1 = FLOAT R0 BY R12;
      F7 = MIN(F7, F1);
      R12 = 0x20;
      R0 = R12 + R0;
      R12 = 0x80;
      COMP(R0, R12);
      IF LE JUMP 0xbd722c;                   // -> wr_returnfx144_else_8.
      R0 = 0x80;
.GLOBAL wr_returnfx144_else_8.;
wr_returnfx144_else_8.:
      DM(31, I2) = R0;
      F7 = F7 - F6;
      R12 = 0x3eb33333;                 // 0.3499999940395355
      F7 = CLIP F7 BY F12;
      F0 = F7 + F6;
      DM(23, I2) = R0;
      R12 = 0x3d000000;                 // 0.03125
      F7 = F7 * F12;
      R0 = DM(29, I2);
      R12 = 0x19660d;
      R0 = R0 * R12 (SSI);
      R12 = 0x3c6ef35f;
      R0 = R12 + R0;
      DM(29, I2) = R0;
      R12 = -0x1f;
      F0 = FLOAT R0 BY R12;
      F0 = F0 * F0;
      F0 = F0 * F0;
      F0 = F0 * F0;
      F0 = F0 * F0;
      F0 = F0 * F0;
      F0 = F0 * F0;
      F0 = F0 * F0;
      R1 = DM(36, I2);
      R12 = 0x3f78d4fe;                 // 0.972000002861023
      F1 = F1 * F12;
      F0 = MAX(F0, F1);
      DM(36, I2) = R0;
      R13 = DM(32, I2);
      F0 = F0 - F13;
      R12 = 0x3e147ae1;                 // 0.14499999582767487
      F0 = F0 * F12;
      F0 = F0 + F13;
      DM(32, I2) = R0;
      R1 = DM(16, I2);
      R12 = 0x0;
      F1 = FLOAT R1 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F1 = F1 * F12;
      R13 = DM(42, I2);
      F1 = F1 - F13;
      R12 = 0x3d851eb8;                 // 0.06499999761581421
      F1 = F1 * F12;
      F1 = F1 + F13;
      DM(42, I2) = R1;
      R12 = 0x3f1eb852;                 // 0.6200000047683716
      F2 = F1 * F12;
      R12 = 0x3ec28f5c;                 // 0.3799999952316284
      F2 = F2 + F12;
      F1 = F1 * F2;
      F2 = F0 * F1;
      R12 = -0x40a8f5c3;                // -0.8399999737739563
      F0 = F2 * F12;
      R12 = 0x3f800000;                 // 1.0
      F0 = F0 + F12;
      DM(33, I2) = R0;
      R3 = DM(17, I2);
      R12 = 0x40;
      R3 = R12 - R3;
      R12 = -0x6;
      F3 = FLOAT R3 BY R12;
      R13 = DM(38, I2);
      F3 = F3 - F13;
      R12 = 0x3d75c28f;                 // 0.05999999865889549
      F3 = F3 * F12;
      F3 = F3 + F13;
      DM(38, I2) = R3;
      R4 = DM(14, I2);
      R12 = 0x0;
      F4 = FLOAT R4 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F4 = F4 * F12;
      R13 = DM(39, I2);
      F4 = F4 - F13;
      R12 = 0x3d4ccccd;                 // 0.05000000074505806
      F4 = F4 * F12;
      F4 = F4 + F13;
      DM(39, I2) = R4;
      R12 = 0x3e851eb8;                 // 0.25999999046325684
      F1 = F4 * F12;
      R12 = 0x3f1c28f6;                 // 0.6100000143051147
      F1 = F1 + F12;
      F1 = F1 * F3;
      R0 = DM(31, I2);
      R12 = 0x20;
      COMP(R0, R12);
      IF NE JUMP 0xbd72d0;                   // -> wr_returnfx144_else_9.
      DM(48, I2) = R1;
.GLOBAL wr_returnfx144_else_9.;
wr_returnfx144_else_9.:
      R0 = DM(48, I2);
      DM(48, I2) = R1;
      F1 = F1 - F0;
      R12 = 0x3d000000;                 // 0.03125
      F1 = F1 * F12;
      DM(49, I2) = R1;
      DM(50, I2) = R0;
      R12 = 0x3e8f5c29;                 // 0.2800000011920929
      F0 = F3 * F12;
      R12 = 0x3f800000;                 // 1.0
      F0 = F0 + F12;
      R12 = 0x40600000;                 // 3.5
      F1 = F4 * F12;
      R12 = 0x40066666;                 // 2.0999999046325684
      F1 = F1 + F12;
      F1 = F1 * F4;
      F1 = F1 * F0;
      F9 = F1 * F1;
      R12 = -0x41555555;                // -0.3333333432674408
      F9 = F9 * F12;
      R12 = 0x3be56042;                 // 0.007000000216066837
      F0 = F1 * F12;
      R12 = 0x3c23d70a;                 // 0.009999999776482582
      F0 = F0 + F12;
      F0 = F0 * F1;
      R12 = 0x3f800000;                 // 1.0
      F0 = F0 + F12;
      R12 = DM(33, I2);
      F0 = F0 * F12;
      DM(37, I2) = R0;
      R12 = DM(44, I2);
      F0 = F0 - F12;
      R12 = 0x3d000000;                 // 0.03125
      F0 = F0 * F12;
      DM(45, I2) = R0;
      R12 = 0x3eb851ec;                 // 0.36000001430511475
      F0 = F3 * F12;
      R12 = 0x3e99999a;                 // 0.30000001192092896
      F0 = F0 + F12;
      F0 = F0 * F4;
      DM(46, I2) = R0;
      R12 = 0x3d800000;                 // 0.0625
      F1 = MAX(F1, F12);
      F0 = RECIPS F1;
      F1 = F1 * F0;
      R12 = 0x40000000;                 // 2.0
      F1 = F12 - F1;
      F0 = F0 * F1;
      DM(47, I2) = R0;
      R8 = DM(13, I2);
      R12 = 0x0;
      F8 = FLOAT R8 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F8 = F8 * F12;
      R13 = DM(40, I2);
      F8 = F8 - F13;
      R12 = 0x3d6147ae;                 // 0.054999999701976776
      F8 = F8 * F12;
      F8 = F8 + F13;
      DM(40, I2) = R8;
      R12 = -0x40947ae1;                // -0.9200000166893005
      F0 = F8 * F12;
      R12 = 0x3f800000;                 // 1.0
      F0 = F0 + F12;
      R12 = -0x40e3d70a;                // -0.6100000143051147
      F1 = F2 * F12;
      R12 = 0x3f800000;                 // 1.0
      F1 = F1 + F12;
      F8 = F0 * F1;
      R10 = DM(15, I2);
      R12 = 0x0;
      F10 = FLOAT R10 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F10 = F10 * F12;
      R13 = DM(41, I2);
      F10 = F10 - F13;
      R12 = 0x3d6147ae;                 // 0.054999999701976776
      F10 = F10 * F12;
      F10 = F10 + F13;
      DM(41, I2) = R10;
      R14 = DM(30, I2);
      R14 = LSHIFT R14 BY -18;
      R12 = 0xf;
      R14 = R14 AND R12;
      R12 = 0x210;
      R14 = R14 * R12 (SSI);
      R12 = -0x7adffffc;
      R14 = R14 + R12;
      R0 = DM(31, I2);
      R12 = 0x20;
      I1 = R14;
      COMP(R0, R12);
      IF NE JUMP 0xbd7389;                   // -> wr_returnfx144_else_10.
      R1 = 0x0;
      DM(-1, I1) = R1;
.GLOBAL wr_returnfx144_else_10.;
wr_returnfx144_else_10.:
      I0 = I5;
      R5 = PASS R8;
      R2 = DM(22, I2);
      R15 = DM(28, I2);
      R3 = DM(47, I2);
      R4 = DM(51, I2);
      R11 = DM(46, I2);
      R8 = DM(50, I2);
      R10 = DM(49, I2);
      R12 = 0x1ff;
      R0 = R2 AND R12;
      R0 = R14 + R0;
      I3 = R0;
      R12 = 0x0;
      F6 = MAX(F6, F12);
      R0 = TRUNC F6;
      F1 = FLOAT R0 BY R12;
      R0 = LSHIFT R0 BY 2;
      R0 = R2 - R0;
      R12 = 0x1ff;
      R0 = R0 AND R12;
      R12 = 0x180;
      COMP(R0,R12);
      IF GT JUMP 0xbd7446;                   // -> ring_general.
      R12 = R14 + R0;
      I1 = R12;
      R7 = PASS R7;
      IF NE JUMP 0xbd73c3;                   // -> wr_returnfx144_else_11.
      JUMP 0xbd73da;                         // -> ring_safe.
.GLOBAL wr_returnfx144_else_11.;
wr_returnfx144_else_11.:
      F13 = F6 - F1;
      R12 = 0x42000000;                 // 32.0
      F0 = F7 * F12;
      F0 = F13 + F0;
      R12 = 0x3a000000;                 // 0.00048828125
      COMP(F0,F12);
      IF LT JUMP 0xbd7446;                   // -> ring_general.
      R12 = 0x3f7fe000;                 // 0.99951171875
      COMP(F0,F12);
      IF GT JUMP 0xbd7446;                   // -> ring_general.
.GLOBAL ring_safe.;
ring_safe.:
      R2 = PASS R1;
      R14 = DM(-1, I1);
      LCNTR = 32, DO tape_stream_end UNTIL LCE;
      R1 = DM(I4,M6);
      R12 = 0x7f800000;
      R0 = R1 AND R12;
      COMP(R0,R12);
      IF EQ R1 = R1 - R1;
      F8 = F8 + F10, DM(I3,M6) = R1;
      F1 = F6 - F2;
      F6 = F6 + F7, R13 = DM(I1,M6);
      F0 = F14 - F13;
      R14 = PASS R13;
      F0 = F0 * F1;
      F13 = F13 + F0;
      F0 = F13 - F15;
      R12 = 0x3e75c28f;                 // 0.23999999463558197
      F1 = F0 * F12;
      F15 = F15 + F1;
      F0 = F0 * F8;
      F13 = F13 + F0;
      F13 = CLIP F13 BY F3;
      F0 = F13 * F13;
      F0 = F0 * F9;
      F0 = F0 * F13;
      F13 = F13 + F0;
      F0 = F13 * F13;
      F0 = F0 - F4;
      R12 = 0x3b03126f;                 // 0.0020000000949949026
      F12 = F0 * F12;
      F4 = F4 + F12;
      F0 = F0 * F11;
      F13 = F13 + F0;
tape_stream_end:
      DM(I5, M6) = F13;
      R2 = DM(22, I2);
      R12 = 0x80;
      R2 = R12 + R2;
      JUMP 0xbd74ca;                         // -> record_done.
.GLOBAL ring_general.;
ring_general.:
      LCNTR = 32, DO tape_general_end UNTIL LCE;
      R1 = DM(I4,M6);
      R12 = 0x7f800000;
      R0 = R1 AND R12;
      COMP(R0,R12);
      IF EQ R1 = R1 - R1;
      F8 = F8 + F10, DM(I3,M6) = R1;
      R12 = 0x0;
      F6 = MAX(F6, F12);
      R0 = TRUNC F6;
      F1 = FLOAT R0 BY R12;
      F1 = F6 - F1;
      R0 = LSHIFT R0 BY 2;
      R0 = R2 - R0;
      R12 = 0x1ff;
      R0 = R0 AND R12;
      R12 = R14 + R0;
      I1 = R12;
      R13 = DM(0, I1);
      R12 = 0x4;
      R2 = R12 + R2;
      F6 = F6 + F7, R0 = DM(-1, I1);
      F0 = F0 - F13;
      F0 = F0 * F1;
      F13 = F13 + F0;
      F0 = F13 - F15;
      R12 = 0x3e75c28f;                 // 0.23999999463558197
      F1 = F0 * F12;
      F15 = F15 + F1;
      F0 = F0 * F8;
      F13 = F13 + F0;
      F13 = CLIP F13 BY F3;
      F0 = F13 * F13;
      F0 = F0 * F9;
      F0 = F0 * F13;
      F13 = F13 + F0;
      F0 = F13 * F13;
      F0 = F0 - F4;
      R12 = 0x3b03126f;                 // 0.0020000000949949026
      F12 = F0 * F12;
      F4 = F4 + F12;
      F0 = F0 * F11;
      F13 = F13 + F0;
tape_general_end:
      DM(I5, M6) = F13;
.GLOBAL record_done.;
record_done.:
      DM(28, I2) = R15;
      DM(51, I2) = R4;
      DM(50, I2) = R8;
      R12 = 0x1ff;
      R0 = R2 AND R12;
      R0 = PASS R0;
      IF NE JUMP 0xbd74e3;                   // -> wr_returnfx144_else_12.
      R14 = I3;
      R12 = 0x200;
      R14 = R14 - R12;
      I1 = R14;
      R1 = DM(-1, I3);
      DM(-1, I1) = R1;
.GLOBAL wr_returnfx144_else_12.;
wr_returnfx144_else_12.:
      R12 = 0x3ff;
      R2 = R2 AND R12;
      DM(22, I2) = R2;
      I4 = I0;
      I5 = I0;
      R0 = I3;
      R12 = 0x80;
      R0 = R0 - R12;
      I3 = R0;
      R8 = PASS R5;
      R3 = DM(26, I2);
      R4 = DM(27, I2);
      R1 = DM(43, I2);
      R10 = DM(41, I2);
      R11 = DM(19, I2);
      R12 = DM(21, I2);
      R14 = DM(44, I2);
      R15 = DM(45, I2);
      R6 = 0x3c4b295f;                  // 0.012400000356137753
      R7 = 0x3f6b851f;                  // 0.9200000166893005
      R2 = 0x3e19999a;                  // 0.15000000596046448
      R9 = 0x3f11eb85;                  // 0.5699999928474426
      LCNTR = 32, DO playback_end UNTIL LCE;
      F0 = F3 * F6, R13 = DM(I4,M6);
      F1 = F1 + F0;
      F0 = F3 * F7;
      F0 = F0 + F1;
      F0 = F13 - F0;
      F0 = F0 * F6;
      F3 = F3 + F0;
      F0 = F3 * F9;
      F5 = F1 * F2;
      F0 = F0 - F5;
      F0 = F0 * F10;
      F13 = F13 + F0, R5 = DM(I3,M6);
      F0 = F13 - F4;
      F0 = F0 * F8;
      F4 = F4 + F0;
      F14 = F14 + F15;
      F13 = F4 * F14;
      F11 = F11 + F12;
      F13 = F13 - F5;
      F13 = F13 * F11;
      F13 = F13 + F5;
playback_end:
      DM(I5, M6) = F13;
      R0 = DM(37, I2);
      DM(44, I2) = R0;
      DM(43, I2) = R1;
      DM(26, I2) = R3;
      DM(27, I2) = R4;
      JUMP 0xbd7829;                         // -> endfx.
.GLOBAL capture.;
capture.:
      R4 = DM(15, I2);
      R12 = 0x3;
      R4 = R4 AND R12;
      R4 = LSHIFT R4 BY 8;
      R0 = DM(11, I2);
      R12 = PASS R4;
      R4 = R12 + R0;
      R12 = 0x8;
      COMP(R4, R12);
      IF GE JUMP 0xbd7577;                   // -> wr_returnfx144_else_13.
      R4 = 0x8;
.GLOBAL wr_returnfx144_else_13.;
wr_returnfx144_else_13.:
      R4 = LSHIFT R4 BY 5;
      R1 = DM(26, I2);
      COMP(R4,R1);
      IF EQ JUMP 0xbd759c;                   // -> samesize.
      R1 = PASS R1;
      IF EQ JUMP 0xbd759a;                   // -> wr_returnfx144_else_14.
      R0 = 0x0;
      DM(22, I2) = R0;
      DM(23, I2) = R0;
      DM(24, I2) = R0;
      DM(25, I2) = R0;
      DM(27, I2) = R0;
      DM(28, I2) = R0;
      DM(31, I2) = R0;
      DM(32, I2) = R0;
      DM(33, I2) = R0;
      DM(36, I2) = R0;
.GLOBAL wr_returnfx144_else_14.;
wr_returnfx144_else_14.:
      DM(26, I2) = R4;
.GLOBAL samesize.;
samesize.:
      R0 = DM(30, I2);
      R3 = DM(25, I2);
      R12 = PASS R0;
      R1 = R12 + R3;
      R2 = DM(22, I2);
      R6 = LSHIFT R2 BY 2;
      R12 = PASS R1;
      R1 = R12 + R6;
      I3 = R1;
      R0 = DM(24, I2);
      R0 = PASS R0;
      IF EQ JUMP 0xbd75b6;                   // -> wr_returnfx144_else_15.
      JUMP 0xbd75d7;                         // -> reading.
.GLOBAL wr_returnfx144_else_15.;
wr_returnfx144_else_15.:
      LCNTR = 32, DO capend UNTIL LCE;
      R5 = DM(I4,M6);
      R0 = LSHIFT R5 BY -23;
      R12 = 0xff;
      R0 = R0 AND R12;
      COMP(R0, R12);
      IF NE JUMP 0xbd75ce;                   // -> wr_returnfx144_else_16.
      R5 = 0x0;
.GLOBAL wr_returnfx144_else_16.;
wr_returnfx144_else_16.:
      DM(I5, M6) = F5;
capend:
      DM(I3, M6) = F5;
      JUMP 0xbd780c;                         // -> advance.
.GLOBAL reading.;
reading.:
      R0 = DM(36, I2);
      R0 = PASS R0;
      IF NE JUMP 0xbd75ed;                   // -> wr_returnfx144_else_17.
      R1 = 0x1;
      DM(36, I2) = R1;
      R0 = 0x0;
      DM(19, I2) = R0;
      R1 = DM(20, I2);
      R12 = 0x3d000000;                 // 0.03125
      F1 = F1 * F12;
      DM(21, I2) = R1;
.GLOBAL wr_returnfx144_else_17.;
wr_returnfx144_else_17.:
      R6 = DM(30, I2);
      R12 = 0x20000;
      R0 = R12 - R3;
      R12 = PASS R6;
      R6 = R12 + R0;
      R3 = DM(23, I2);
      R8 = DM(13, I2);
      R10 = LSHIFT R4 BY 14;
      R9 = 0x0;
      R11 = 0x0;
      R15 = 0x0;
      R8 = LSHIFT R8 BY 8;
      R0 = DM(13, I2);
      R12 = 0x7f;
      COMP(R0, R12);
      IF NE JUMP 0xbd7612;                   // -> wr_returnfx144_else_18.
      R8 = 0x8000;
.GLOBAL wr_returnfx144_else_18.;
wr_returnfx144_else_18.:
      R0 = DM(16, I2);
      R0 = PASS R0;
      IF EQ JUMP 0xbd762a;                   // -> wr_returnfx144_else_19.
      R1 = 0x0;
      R8 = R1 - R8;
      R1 = DM(33, I2);
      R1 = PASS R1;
      IF NE JUMP 0xbd762a;                   // -> wr_returnfx144_else_20.
      R12 = 0x4000;
      R3 = R10 - R12;
      R0 = 0x1;
      DM(33, I2) = R0;
.GLOBAL wr_returnfx144_else_20.;
wr_returnfx144_else_20.:
.GLOBAL wr_returnfx144_else_19.;
wr_returnfx144_else_19.:
      R9 = DM(12, I2);
      R12 = 0x0;
      F9 = FLOAT R9 BY R12;
      R12 = 0x3bd392aa;                 // 0.006456692703068256
      F9 = F9 * F12;
      R11 = DM(17, I2);
      R12 = 0x0;
      F11 = FLOAT R11 BY R12;
      R12 = 0x3bf51d6e;                 // 0.0074803149327635765
      F11 = F11 * F12;
      R12 = 0x3d0f5c29;                 // 0.03500000014901161
      F11 = F11 + F12;
      R15 = DM(27, I2);
      R0 = DM(14, I2);
      R0 = R0 + 1;
      R12 = 0x0;
      F0 = FLOAT R0 BY R12;
      F7 = RECIPS F0;
      R12 = 0x40000000;                 // 2.0
      F1 = F7 * F0;
      F1 = F12 - F1;
      F7 = F7 * F1;
      R14 = DM(34, I2);
      R13 = DM(31, I2);
      R0 = PASS R9;
      R9 = PASS R6;
      R6 = PASS R0;
      R12 = LSHIFT R8 BY 5;
      R0 = R12 + R3;
      IF LT JUMP 0xbd7758;                   // -> seam.
      COMP(R0,R10);
      IF GE JUMP 0xbd7758;                   // -> seam.
      R1 = R3 OR R8;
      R12 = 0x3fff;
      R1 = R1 AND R12;
      IF EQ JUMP 0xbd767f;                   // -> on_grid.
      R12 = 0x4000;
      R1 = R10 - R12;
      COMP(R3,R1);
      IF GE JUMP 0xbd7758;                   // -> seam.
      COMP(R0,R1);
      IF GE JUMP 0xbd7758;                   // -> seam.
      JUMP 0xbd76e0;                         // -> in_grid.
.GLOBAL on_grid.;
on_grid.:
.GLOBAL whole_reverse.;
whole_reverse.:
      R2 = DM(19, I2);
      R10 = DM(21, I2);
      LCNTR = 32, DO whole_reverse_end UNTIL LCE;
      R5 = DM(I4,M6);
      R12 = 0x7f800000;
      R0 = R5 AND R12;
      COMP(R0,R12);
      IF EQ R5 = R5 - R5;
      R0 = LSHIFT R3 BY -14;
      R0 = LSHIFT R0 BY 2;
      R0 = R9 + R0;
      I1 = R0;
      F14 = F14 + F7, R0 = DM(0, I1);
      R12 = 0x3f800000;                 // 1.0
      F14 = MIN(F14, F12);
      F0 = F0 - F13;
      F0 = F0 * F14;
      F13 = F13 + F0;
      F0 = F13 - F15;
      F0 = F0 * F11;
      F15 = F15 + F0;
      F0 = F15 * F6;
      F0 = F0 + F5;
      R12 = 0x40000000;                 // 2.0
      F0 = CLIP F0 BY F12;
      DM(I3, M6) = F0;
      R3 = R8 + R3;
      F2 = F2 + F10;
      F0 = F13 - F5;
      F0 = F0 * F2;
      F0 = F0 + F5;
whole_reverse_end:
      DM(I5, M6) = F0;
      JUMP 0xbd7800;                         // -> save_bank.
.GLOBAL in_grid.;
in_grid.:
.GLOBAL frac_reverse.;
frac_reverse.:
      R4 = -0xe;
      R2 = DM(19, I2);
      R10 = DM(21, I2);
      LCNTR = 32, DO frac_reverse_end UNTIL LCE;
      R5 = DM(I4,M6);
      R12 = 0x7f800000;
      R0 = R5 AND R12;
      COMP(R0,R12);
      IF EQ R5 = R5 - R5;
      R0 = LSHIFT R3 BY -14;
      R0 = LSHIFT R0 BY 2;
      R0 = R9 + R0;
      I1 = R0;
      R12 = 0x3fff;
      R12 = R3 AND R12;
      F12 = FLOAT R12 BY R4;
      R1 = DM(0, I1);
      F14 = F14 + F7, R0 = DM(1, I1);
      F0 = F0 - F1;
      F0 = F0 * F12;
      F0 = F0 + F1;
      R12 = 0x3f800000;                 // 1.0
      F14 = MIN(F14, F12);
      F0 = F0 - F13;
      F0 = F0 * F14;
      F13 = F13 + F0;
      F0 = F13 - F15;
      F0 = F0 * F11;
      F15 = F15 + F0;
      F0 = F15 * F6;
      F0 = F0 + F5;
      R12 = 0x40000000;                 // 2.0
      F0 = CLIP F0 BY F12;
      DM(I3, M6) = F0;
      R3 = R8 + R3;
      F2 = F2 + F10;
      F0 = F13 - F5;
      F0 = F0 * F2;
      F0 = F0 + F5;
frac_reverse_end:
      DM(I5, M6) = F0;
      JUMP 0xbd7800;                         // -> save_bank.
.GLOBAL seam.;
seam.:
      LCNTR = 32, DO crossend UNTIL LCE;
      R5 = DM(I4,M6);
      R12 = 0x7f800000;
      R0 = R5 AND R12;
      COMP(R0,R12);
      IF EQ R5 = R5 - R5;
      R0 = LSHIFT R3 BY -14;
      R1 = LSHIFT R0 BY 2;
      R1 = R9 + R1;
      I1 = R1;
      R1 = DM(0, I1);
      R0 = R0 + 1;
      COMP(R0,R4);
      IF GE R0 = R0 - R0;
      R0 = LSHIFT R0 BY 2;
      R0 = R9 + R0;
      I1 = R0;
      R12 = 0x3fff;
      R12 = R3 AND R12;
      R2 = -0xe;
      F12 = FLOAT R12 BY R2;
      F14 = F14 + F7, R0 = DM(0, I1);
      F0 = F0 - F1;
      F0 = F0 * F12;
      F0 = F0 + F1;
      R12 = 0x3f800000;                 // 1.0
      F14 = MIN(F14, F12);
      F0 = F0 - F13;
      F0 = F0 * F14;
      F13 = F13 + F0;
      F0 = F13 - F15;
      F0 = F0 * F11;
      F15 = F15 + F0;
      F0 = F15 * F6;
      F0 = F0 + F5;
      R12 = 0x40000000;                 // 2.0
      F0 = CLIP F0 BY F12;
      DM(I3, M6) = F0;
      R3 = R8 + R3;
      COMP(R3,R10);
      IF LT JUMP 0xbd77dc;                   // -> less_end.
      R3 = R3 - R10;
      R14 = 0x0;
      JUMP 0xbd77e8;                         // -> in_bounds.
.GLOBAL less_end.;
less_end.:
      R3 = PASS R3;
      IF GE JUMP 0xbd77e8;                   // -> in_bounds.
      R3 = R10 + R3;
      R14 = 0x0;
.GLOBAL in_bounds.;
in_bounds.:
      R0 = DM(21, I2);
      R1 = DM(19, I2);
      F1 = F1 + F0;
      DM(19, I2) = R1;
      F0 = F13 - F5;
      F0 = F0 * F1;
      F0 = F0 + F5;
crossend:
      DM(I5, M6) = F0;
.GLOBAL save_bank.;
save_bank.:
      DM(31, I2) = R13;
      DM(34, I2) = R14;
      DM(23, I2) = R3;
      DM(27, I2) = R15;
      R2 = DM(22, I2);
      R4 = DM(26, I2);
.GLOBAL advance.;
advance.:
      R12 = 0x20;
      R2 = R12 + R2;
      COMP(R2,R4);
      IF LT JUMP 0xbd7827;                   // -> offset.
      R2 = 0x0;
      R3 = DM(25, I2);
      R12 = 0x20000;
      R3 = R12 - R3;
      DM(25, I2) = R3;
      R0 = 0x1;
      DM(24, I2) = R0;
      R0 = 0x0;
      DM(34, I2) = R0;
.GLOBAL offset.;
offset.:
      DM(22, I2) = R2;
.GLOBAL endfx.;
endfx.:
      R0 = DM(20, I2);
      DM(19, I2) = R0;
.GLOBAL side.;
side.:
      R0 = DM(0x200e8a9c);
      R0 = R0 + 1;
      DM(0x200e8a9c) = R0;
      R12 = 0x2;
      COMP(R0,R12);
      IF LT JUMP 0xbd6e50;                   // -> channel.
      R0 = 0x0;
      DM(0x200e8a90) = R0;
      JUMP 0xbf65c3;                    // level
.returnfx144..end:
      .type returnfx144.,STT_FUNC;
