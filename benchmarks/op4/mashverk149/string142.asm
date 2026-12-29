.SECTION/PM seg_pmco;
.GLOBAL string142.;
string142.:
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
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R12 = -0x8;
      F4 = FLOAT R4 BY R12;
      R12 = 0x42800000;                 // 64.0
      F4 = F4 - F12;
      DM(0x200bf000) = R4;
      R4 = DM(5, I3);
      R4 = LSHIFT R4 BY R11;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R12 = -0x8;
      F4 = FLOAT R4 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F4 = F4 * F12;
      DM(0x200bf004) = R4;
      R4 = DM(6, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R12 = -0x8;
      F4 = FLOAT R4 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F4 = F4 * F12;
      DM(0x200bf008) = R4;
      R4 = DM(7, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R12 = -0x8;
      F4 = FLOAT R4 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F4 = F4 * F12;
      DM(0x200bf00c) = R4;
      R4 = DM(8, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R12 = -0x8;
      F4 = FLOAT R4 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F4 = F4 * F12;
      DM(0x200bf010) = R4;
      R4 = DM(8, I3);
      R4 = LSHIFT R4 BY R11;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R12 = -0x8;
      F4 = FLOAT R4 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F4 = F4 * F12;
      DM(0x200bf014) = R4;
      R4 = DM(9, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R12 = -0x8;
      F4 = FLOAT R4 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F4 = F4 * F12;
      DM(0x200bf018) = R4;
      R4 = DM(9, I3);
      R4 = LSHIFT R4 BY R11;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R12 = -0x8;
      F4 = FLOAT R4 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F4 = F4 * F12;
      DM(0x200bf01c) = R4;
      R0 = DM(0x2dde9c);
      I2 = R0;
      R0 = DM(0, I2);                   // on
      R12 = 0x58c;
      COMP(R0, R12);
      IF EQ JUMP 0xbf6112;                   // -> wr_string142_else_1.
      DM(0, I2) = R12;                  // on
      R4 = 0x0;
      DM(14, I2) = R4;
      DM(15, I2) = R4;
      DM(16, I2) = R4;
      DM(17, I2) = R4;
      DM(18, I2) = R4;
      DM(19, I2) = R4;
      DM(20, I2) = R4;
      DM(21, I2) = R4;
      DM(22, I2) = R4;
      DM(23, I2) = R4;
      DM(24, I2) = R4;
      DM(25, I2) = R4;
      DM(26, I2) = R4;
      DM(27, I2) = R4;
      DM(28, I2) = R4;
      DM(29, I2) = R4;
      R4 = DM(0x2dde80);
      R4 = LSHIFT R4 BY 28;
      DM(21, I2) = R4;
      R4 = LSHIFT R4 BY 1;
      DM(22, I2) = R4;
.GLOBAL wr_string142_else_1.;
wr_string142_else_1.:
      R4 = DM(0x2ddfd0);
      R5 = DM(0x200bf000);
      F4 = F4 + F5;
      R12 = 0x428a0000;                 // 69.0
      F4 = F4 - F12;
      R12 = 0x3daaaaab;                 // 0.0833333358168602
      F4 = F4 * F12;
      F15 = PASS F4;
      I12 = 0xbf6128;                        // return address - 1: wr_string142_ret_2. - 1
      JUMP 0xbf65c8;                         // -> wr_string142_sub_exp2.
.GLOBAL wr_string142_ret_2.;
wr_string142_ret_2.:
      F4 = PASS F15;
      R12 = 0x3c162fc9;                 // 0.009166666306555271
      F4 = F4 * F12;
      DM(0x200bf020) = R4;
      R4 = DM(0x200bf020);
      R12 = 0x3f000000;                 // 0.5
      F4 = F4 * F12;
      R10 = 0x200b5408;
      R12 = 0x3ccccccd;                 // 0.02500000037252903
      COMP(F4, F12);
      IF LE JUMP 0xbf6146;                   // -> wr_string142_else_3.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_string142_else_3.;
wr_string142_else_3.:
      R12 = 0x3d4ccccd;                 // 0.05000000074505806
      COMP(F4, F12);
      IF LE JUMP 0xbf6150;                   // -> wr_string142_else_4.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_string142_else_4.;
wr_string142_else_4.:
      R12 = 0x3dcccccd;                 // 0.10000000149011612
      COMP(F4, F12);
      IF LE JUMP 0xbf615a;                   // -> wr_string142_else_5.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_string142_else_5.;
wr_string142_else_5.:
      R12 = 0x3e4ccccd;                 // 0.20000000298023224
      COMP(F4, F12);
      IF LE JUMP 0xbf6164;                   // -> wr_string142_else_6.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_string142_else_6.;
wr_string142_else_6.:
      R5 = DM(0x200bf004);
      R6 = DM(0x200bf01c);
      F5 = F5 * F6;
      R12 = 0x3ec7ae14;                 // 0.38999998569488525
      F5 = F5 * F12;
      R12 = 0x3eeb851f;                 // 0.46000000834465027
      COMP(F4, F12);
      IF LE JUMP 0xbf6178;                   // -> wr_string142_else_7.
      R5 = 0x0;                         // 0.0
.GLOBAL wr_string142_else_7.;
wr_string142_else_7.:
      R14 = DM(17, I2);
      F15 = F5 - F14;
      R12 = 0x3d000000;                 // 0.03125
      F15 = F15 * F12;
      DM(17, I2) = R5;
      R12 = 0x3eeb851f;                 // 0.46000000834465027
      F4 = MIN(F4, F12);
      R12 = 0x4f800000;                 // 4294967296.0
      F4 = F4 * F12;
      R9 = TRUNC F4;
      R8 = DM(14, I2);
      R0 = DM(0x2ddfa8);
      I3 = R0;
      R12 = -0x19;
      LCNTR = 32, DO string142rank0 UNTIL LCE;
      R0 = LSHIFT R8 BY -25;
      R0 = LSHIFT R0 BY 2;
      R3 = R10 + R0;
      F14 = F14 + F15, I1 = R3;
      R1 = FEXT R8 BY 0:25;
      F1 = FLOAT R1 BY R12, R2 = DM(0, I1);
      R8 = R8 + R9, R3 = DM(1, I1);
      F3 = F3 - F2;
      F3 = F3 * F1;
      F2 = F2 + F3;
      F2 = F2 * F14;
string142rank0:
      DM(I3, M6) = F2;
      DM(14, I2) = R8;
      R4 = DM(0x200bf020);
      R12 = 0x3f800000;                 // 1.0
      F4 = F4 * F12;
      R10 = 0x200b5408;
      R12 = 0x3ccccccd;                 // 0.02500000037252903
      COMP(F4, F12);
      IF LE JUMP 0xbf61d3;                   // -> wr_string142_else_8.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_string142_else_8.;
wr_string142_else_8.:
      R12 = 0x3d4ccccd;                 // 0.05000000074505806
      COMP(F4, F12);
      IF LE JUMP 0xbf61dd;                   // -> wr_string142_else_9.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_string142_else_9.;
wr_string142_else_9.:
      R12 = 0x3dcccccd;                 // 0.10000000149011612
      COMP(F4, F12);
      IF LE JUMP 0xbf61e7;                   // -> wr_string142_else_10.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_string142_else_10.;
wr_string142_else_10.:
      R12 = 0x3e4ccccd;                 // 0.20000000298023224
      COMP(F4, F12);
      IF LE JUMP 0xbf61f1;                   // -> wr_string142_else_11.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_string142_else_11.;
wr_string142_else_11.:
      R5 = DM(0x200bf008);
      R6 = DM(0x200bf01c);
      F5 = F5 * F6;
      R12 = 0x3ec7ae14;                 // 0.38999998569488525
      F5 = F5 * F12;
      R12 = 0x3eeb851f;                 // 0.46000000834465027
      COMP(F4, F12);
      IF LE JUMP 0xbf6205;                   // -> wr_string142_else_12.
      R5 = 0x0;                         // 0.0
.GLOBAL wr_string142_else_12.;
wr_string142_else_12.:
      R14 = DM(18, I2);
      F15 = F5 - F14;
      R12 = 0x3d000000;                 // 0.03125
      F15 = F15 * F12;
      DM(18, I2) = R5;
      R12 = 0x3eeb851f;                 // 0.46000000834465027
      F4 = MIN(F4, F12);
      R12 = 0x4f800000;                 // 4294967296.0
      F4 = F4 * F12;
      R9 = TRUNC F4;
      R8 = DM(15, I2);
      R0 = DM(0x2ddfa8);
      I3 = R0;
      R12 = -0x19;
      LCNTR = 32, DO string142rank1 UNTIL LCE;
      R0 = LSHIFT R8 BY -25;
      R0 = LSHIFT R0 BY 2;
      R3 = R10 + R0;
      F14 = F14 + F15, I1 = R3;
      R1 = FEXT R8 BY 0:25;
      F1 = FLOAT R1 BY R12, R2 = DM(0, I1);
      R8 = R8 + R9, R3 = DM(1, I1);
      F3 = F3 - F2;
      F3 = F3 * F1;
      F2 = F2 + F3;
      F2 = F2 * F14, R6 = DM(0, I3);
      F2 = F2 + F6;
string142rank1:
      DM(I3, M6) = F2;
      DM(15, I2) = R8;
      R4 = DM(0x200bf020);
      R12 = 0x40000000;                 // 2.0
      F4 = F4 * F12;
      R10 = 0x200b5408;
      R12 = 0x3ccccccd;                 // 0.02500000037252903
      COMP(F4, F12);
      IF LE JUMP 0xbf6263;                   // -> wr_string142_else_13.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_string142_else_13.;
wr_string142_else_13.:
      R12 = 0x3d4ccccd;                 // 0.05000000074505806
      COMP(F4, F12);
      IF LE JUMP 0xbf626d;                   // -> wr_string142_else_14.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_string142_else_14.;
wr_string142_else_14.:
      R12 = 0x3dcccccd;                 // 0.10000000149011612
      COMP(F4, F12);
      IF LE JUMP 0xbf6277;                   // -> wr_string142_else_15.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_string142_else_15.;
wr_string142_else_15.:
      R12 = 0x3e4ccccd;                 // 0.20000000298023224
      COMP(F4, F12);
      IF LE JUMP 0xbf6281;                   // -> wr_string142_else_16.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_string142_else_16.;
wr_string142_else_16.:
      R5 = DM(0x200bf00c);
      R6 = DM(0x200bf01c);
      F5 = F5 * F6;
      R12 = 0x3ec7ae14;                 // 0.38999998569488525
      F5 = F5 * F12;
      R12 = 0x3eeb851f;                 // 0.46000000834465027
      COMP(F4, F12);
      IF LE JUMP 0xbf6295;                   // -> wr_string142_else_17.
      R5 = 0x0;                         // 0.0
.GLOBAL wr_string142_else_17.;
wr_string142_else_17.:
      R14 = DM(19, I2);
      F15 = F5 - F14;
      R12 = 0x3d000000;                 // 0.03125
      F15 = F15 * F12;
      DM(19, I2) = R5;
      R12 = 0x3eeb851f;                 // 0.46000000834465027
      F4 = MIN(F4, F12);
      R12 = 0x4f800000;                 // 4294967296.0
      F4 = F4 * F12;
      R9 = TRUNC F4;
      R8 = DM(16, I2);
      R0 = DM(0x2ddfa8);
      I3 = R0;
      R12 = -0x19;
      LCNTR = 32, DO string142rank2 UNTIL LCE;
      R0 = LSHIFT R8 BY -25;
      R0 = LSHIFT R0 BY 2;
      R3 = R10 + R0;
      F14 = F14 + F15, I1 = R3;
      R1 = FEXT R8 BY 0:25;
      F1 = FLOAT R1 BY R12, R2 = DM(0, I1);
      R8 = R8 + R9, R3 = DM(1, I1);
      F3 = F3 - F2;
      F3 = F3 * F1;
      F2 = F2 + F3;
      F2 = F2 * F14, R6 = DM(0, I3);
      F2 = F2 + F6;
string142rank2:
      DM(I3, M6) = F2;
      DM(16, I2) = R8;
      R0 = DM(0x2dde80);
      R0 = LSHIFT R0 BY 11;
      R10 = 0x200ee000;
      R10 = R10 + R0;
      DM(0x200bf024) = R10;
      R8 = DM(20, I2);
      R0 = LSHIFT R8 BY 2;
      R0 = R10 + R0;
      I4 = R0;
      R12 = 0x20;
      R0 = R8 + R12;
      R12 = 0x1ff;
      R0 = R0 AND R12;
      DM(20, I2) = R0;
      R12 = 0x0;
      F8 = FLOAT R8 BY R12;
      R12 = 0x44800000;                 // 1024.0
      F8 = F8 + F12;
      DM(0x200bf028) = R8;
      R4 = DM(0x200bf010);
      F4 = F4 * F4;
      R12 = 0x3f666666;                 // 0.8999999761581421
      F4 = F4 * F12;
      R12 = 0x3d6147ae;                 // 0.054999999701976776
      F4 = F4 + F12;
      R14 = DM(23, I2);
      F15 = F4 - F14;
      R12 = 0x3d000000;                 // 0.03125
      F15 = F15 * F12;
      DM(23, I2) = R4;
      R7 = DM(24, I2);
      R0 = DM(0x2ddfa8);
      I3 = R0;
      LCNTR = 32, DO string142tone UNTIL LCE;
      R0 = DM(I3, M6);
      F14 = F14 + F15;
      F0 = F0 - F7;
      F0 = F0 * F14;
      F7 = F7 + F0;
string142tone:
      DM(I4, M6) = F7;
      DM(24, I2) = R7;
      R4 = DM(0x200bf014);
      R12 = 0x3f828f5c;                 // 1.0199999809265137
      F4 = F4 * F12;
      R12 = 0x3e19999a;                 // 0.15000000596046448
      F4 = F4 + F12;
      R12 = 0x4a2ec33e;                 // 2863311.5
      F4 = F4 * F12;
      R4 = TRUNC F4;
      R8 = DM(21, I2);
      R8 = R8 + R4;
      DM(21, I2) = R8;
      R4 = DM(0x200bf014);
      R12 = 0x40866666;                 // 4.199999809265137
      F4 = F4 * F12;
      R12 = 0x4059999a;                 // 3.4000000953674316
      F4 = F4 + F12;
      R12 = 0x4a2ec33e;                 // 2863311.5
      F4 = F4 * F12;
      R4 = TRUNC F4;
      R8 = DM(22, I2);
      R8 = R8 + R4;
      DM(22, I2) = R8;
      R4 = 0x43600000;                  // 224.0
      R8 = DM(21, I2);
      R12 = 0x0;
      R8 = R8 + R12;
      R0 = LSHIFT R8 BY -24;
      R0 = LSHIFT R0 BY 2;
      R10 = 0x2e4b00;
      R0 = R10 + R0;
      I1 = R0;
      R1 = FEXT R8 BY 0:24;
      R12 = -0x18;
      F1 = FLOAT R1 BY R12;
      R2 = DM(0, I1);
      R3 = DM(1, I1);
      F3 = F3 - F2;
      F3 = F3 * F1;
      F2 = F2 + F3;
      R12 = 0x42f20000;                 // 121.0
      F2 = F2 * F12;
      F4 = F4 + F2;
      R8 = DM(22, I2);
      R12 = 0x0;
      R8 = R8 + R12;
      R0 = LSHIFT R8 BY -24;
      R0 = LSHIFT R0 BY 2;
      R0 = R10 + R0;
      I1 = R0;
      R1 = FEXT R8 BY 0:24;
      R12 = -0x18;
      F1 = FLOAT R1 BY R12;
      R2 = DM(0, I1);
      R3 = DM(1, I1);
      F3 = F3 - F2;
      F3 = F3 * F1;
      F2 = F2 + F3;
      R12 = 0x41600000;                 // 14.0
      F2 = F2 * F12;
      F4 = F4 + F2;
      R14 = DM(25, I2);
      F15 = F4 - F14;
      R12 = 0x3d000000;                 // 0.03125
      F15 = F15 * F12;
      DM(25, I2) = R4;
      R8 = DM(0x200bf028);
      F8 = F8 - F14;
      R9 = 0x3f800000;                  // 1.0
      F9 = F9 - F15;
      R10 = DM(0x200bf024);
      R11 = 0x1ff;
      R12 = 0x0;
      R13 = 0x1;
      R0 = 0x200bf040;
      I4 = R0;
      LCNTR = 32, DO string142tap0 UNTIL LCE;
      R0 = TRUNC F8;
      F1 = FLOAT R0 BY R12;
      F1 = F8 - F1;
      F8 = F8 + F9;
      R2 = R0 AND R11;
      R2 = LSHIFT R2 BY 2;
      R2 = R10 + R2;
      I1 = R2;
      R0 = R13 + R0;
      R0 = R0 AND R11;
      R0 = LSHIFT R0 BY 2;
      R0 = R10 + R0;
      R2 = DM(0, I1);
      I1 = R0;
      R3 = DM(0, I1);
      F3 = F3 - F2;
      F3 = F3 * F1;
      F2 = F2 + F3;
string142tap0:
      DM(I4, M6) = F2;
      R4 = 0x43600000;                  // 224.0
      R8 = DM(21, I2);
      R12 = 0x55555555;
      R8 = R8 + R12;
      R0 = LSHIFT R8 BY -24;
      R0 = LSHIFT R0 BY 2;
      R10 = 0x2e4b00;
      R0 = R10 + R0;
      I1 = R0;
      R1 = FEXT R8 BY 0:24;
      R12 = -0x18;
      F1 = FLOAT R1 BY R12;
      R2 = DM(0, I1);
      R3 = DM(1, I1);
      F3 = F3 - F2;
      F3 = F3 * F1;
      F2 = F2 + F3;
      R12 = 0x42f20000;                 // 121.0
      F2 = F2 * F12;
      F4 = F4 + F2;
      R8 = DM(22, I2);
      R12 = -0x55555555;
      R8 = R8 + R12;
      R0 = LSHIFT R8 BY -24;
      R0 = LSHIFT R0 BY 2;
      R0 = R10 + R0;
      I1 = R0;
      R1 = FEXT R8 BY 0:24;
      R12 = -0x18;
      F1 = FLOAT R1 BY R12;
      R2 = DM(0, I1);
      R3 = DM(1, I1);
      F3 = F3 - F2;
      F3 = F3 * F1;
      F2 = F2 + F3;
      R12 = 0x41600000;                 // 14.0
      F2 = F2 * F12;
      F4 = F4 + F2;
      R14 = DM(26, I2);
      F15 = F4 - F14;
      R12 = 0x3d000000;                 // 0.03125
      F15 = F15 * F12;
      DM(26, I2) = R4;
      R8 = DM(0x200bf028);
      F8 = F8 - F14;
      R9 = 0x3f800000;                  // 1.0
      F9 = F9 - F15;
      R10 = DM(0x200bf024);
      R11 = 0x1ff;
      R12 = 0x0;
      R13 = 0x1;
      R0 = 0x200bf040;
      I4 = R0;
      LCNTR = 32, DO string142tap1 UNTIL LCE;
      R0 = TRUNC F8;
      F1 = FLOAT R0 BY R12;
      F1 = F8 - F1;
      F8 = F8 + F9;
      R2 = R0 AND R11;
      R2 = LSHIFT R2 BY 2;
      R2 = R10 + R2;
      I1 = R2;
      R0 = R13 + R0;
      R0 = R0 AND R11;
      R0 = LSHIFT R0 BY 2;
      R0 = R10 + R0;
      R2 = DM(0, I1);
      I1 = R0;
      R3 = DM(0, I1);
      F3 = F3 - F2;
      F3 = F3 * F1;
      F2 = F2 + F3;
      R6 = DM(0, I4);
      F2 = F2 + F6;
string142tap1:
      DM(I4, M6) = F2;
      R4 = 0x43600000;                  // 224.0
      R8 = DM(21, I2);
      R12 = -0x55555556;
      R8 = R8 + R12;
      R0 = LSHIFT R8 BY -24;
      R0 = LSHIFT R0 BY 2;
      R10 = 0x2e4b00;
      R0 = R10 + R0;
      I1 = R0;
      R1 = FEXT R8 BY 0:24;
      R12 = -0x18;
      F1 = FLOAT R1 BY R12;
      R2 = DM(0, I1);
      R3 = DM(1, I1);
      F3 = F3 - F2;
      F3 = F3 * F1;
      F2 = F2 + F3;
      R12 = 0x42f20000;                 // 121.0
      F2 = F2 * F12;
      F4 = F4 + F2;
      R8 = DM(22, I2);
      R12 = 0x55555556;
      R8 = R8 + R12;
      R0 = LSHIFT R8 BY -24;
      R0 = LSHIFT R0 BY 2;
      R0 = R10 + R0;
      I1 = R0;
      R1 = FEXT R8 BY 0:24;
      R12 = -0x18;
      F1 = FLOAT R1 BY R12;
      R2 = DM(0, I1);
      R3 = DM(1, I1);
      F3 = F3 - F2;
      F3 = F3 * F1;
      F2 = F2 + F3;
      R12 = 0x41600000;                 // 14.0
      F2 = F2 * F12;
      F4 = F4 + F2;
      R14 = DM(27, I2);
      F15 = F4 - F14;
      R12 = 0x3d000000;                 // 0.03125
      F15 = F15 * F12;
      DM(27, I2) = R4;
      R8 = DM(0x200bf028);
      F8 = F8 - F14;
      R9 = 0x3f800000;                  // 1.0
      F9 = F9 - F15;
      R10 = DM(0x200bf024);
      R11 = 0x1ff;
      R12 = 0x0;
      R13 = 0x1;
      R0 = 0x200bf040;
      I4 = R0;
      LCNTR = 32, DO string142tap2 UNTIL LCE;
      R0 = TRUNC F8;
      F1 = FLOAT R0 BY R12;
      F1 = F8 - F1;
      F8 = F8 + F9;
      R2 = R0 AND R11;
      R2 = LSHIFT R2 BY 2;
      R2 = R10 + R2;
      I1 = R2;
      R0 = R13 + R0;
      R0 = R0 AND R11;
      R0 = LSHIFT R0 BY 2;
      R0 = R10 + R0;
      R2 = DM(0, I1);
      I1 = R0;
      R3 = DM(0, I1);
      F3 = F3 - F2;
      F3 = F3 * F1;
      F2 = F2 + F3;
      R6 = DM(0, I4);
      F2 = F2 + F6;
string142tap2:
      DM(I4, M6) = F2;
      R8 = DM(28, I2);
      R12 = 0x10;
      R4 = DM(0x200bf018);
      COMP(R8, R12);
      IF GE JUMP 0xbf657b;                   // -> wr_string142_else_18.
      R8 = R8 + 1;
      DM(28, I2) = R8;
      R4 = 0x0;                         // 0.0
.GLOBAL wr_string142_else_18.;
wr_string142_else_18.:
      R14 = DM(29, I2);
      F15 = F4 - F14;
      R12 = 0x3d000000;                 // 0.03125
      F15 = F15 * F12;
      DM(29, I2) = R4;
      R0 = DM(0x2ddfa8);
      I3 = R0;
      R0 = 0x200bf040;
      I4 = R0;
      R8 = DM(20, I2);
      R12 = 0x20;
      R8 = R8 - R12;
      R12 = 0x1ff;
      R8 = R8 AND R12;
      R8 = LSHIFT R8 BY 2;
      R10 = DM(0x200bf024);
      R0 = R10 + R8;
      I1 = R0;
      R6 = 0x3eb851ec;                  // 0.36000001430511475
      R7 = 0x3efae148;                  // 0.49000000953674316
      LCNTR = 32, DO string142mix UNTIL LCE;
      R2 = DM(I1, M6);
      R3 = DM(I4, M6);
      F14 = F14 + F15;
      F0 = F2 * F6;
      F3 = F3 * F7;
      F3 = F3 - F0;
      F3 = F3 * F14;
      F2 = F2 + F3;
string142mix:
      DM(I3, M6) = F2;
      JUMP 0xbe12bf;                    // normal output
.GLOBAL wr_string142_sub_exp2.;
wr_string142_sub_exp2.:
      R12 = 0x41800000;                 // 16.0
      F15 = F15 + F12;
      F15 = F15 * F12;
      R12 = 0x0;
      F15 = MAX(F15, F12);
      R12 = 0x43ffffdf;                 // 511.9989929199219
      F15 = MIN(F15, F12);
      R0 = TRUNC F15;
      R12 = 0x0;
      F1 = FLOAT R0 BY R12;
      F1 = F15 - F1;
      R0 = LSHIFT R0 BY 2;
      R12 = 0x200d8900;
      R0 = R12 + R0;
      I1 = R0;
      R2 = DM(0, I1);
      R3 = DM(1, I1);
      F3 = F3 - F2;
      F3 = F1 * F3;
      F15 = F2 + F3;
      JUMP (M14, I12);
.string142..end:
      .type string142.,STT_FUNC;
