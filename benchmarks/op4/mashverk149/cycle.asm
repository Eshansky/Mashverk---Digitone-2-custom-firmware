.SECTION/PM seg_pmco;
.GLOBAL cycle.;
cycle.:
      R12 = 0xf;
      COMP(R0,R12);
      IF EQ JUMP 0xbf4880;              // BUS
      R12 = 0xe;
      COMP(R0,R12);
      IF NE JUMP 0xbf2000;              // VECTOR/SPECTRAL/TWIN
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
      DM(0x2ddee0) = R4;
      R4 = DM(9, I3);
      R4 = LSHIFT R4 BY R11;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R12 = -0x8;
      F4 = FLOAT R4 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F4 = F4 * F12;
      DM(0x2ddee4) = R4;
      R4 = DM(6, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R12 = -0x8;
      F4 = FLOAT R4 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F4 = F4 * F12;
      DM(0x2ddee8) = R4;
      R4 = DM(5, I3);
      R4 = LSHIFT R4 BY R11;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -8;
      DM(0x2ddeec) = R4;
      R4 = DM(10, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -8;
      DM(0x2ddef0) = R4;
      R4 = DM(10, I3);
      R4 = LSHIFT R4 BY R11;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R12 = -0x8;
      F4 = FLOAT R4 BY R12;
      R12 = 0x42800000;                 // 64.0
      F4 = F4 - F12;
      R12 = 0x3c820821;                 // 0.01587301678955555
      F4 = F4 * F12;
      DM(0x2ddef4) = R4;
      R4 = DM(11, I3);
      R4 = LSHIFT R4 BY R11;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R12 = -0x8;
      F4 = FLOAT R4 BY R12;
      R12 = 0x42800000;                 // 64.0
      F4 = F4 - F12;
      R12 = 0x3c820821;                 // 0.01587301678955555
      F4 = F4 * F12;
      DM(0x2ddef8) = R4;
      R4 = DM(12, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -8;
      R12 = 0xb;
      R4 = MIN(R4, R12);
      DM(0x2ddefc) = R4;
      R4 = DM(12, I3);
      R4 = LSHIFT R4 BY R11;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R12 = -0x8;
      F4 = FLOAT R4 BY R12;
      R12 = 0x42800000;                 // 64.0
      F4 = F4 - F12;
      DM(0x2ddf00) = R4;
      R4 = DM(13, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R12 = -0x8;
      F4 = FLOAT R4 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F4 = F4 * F12;
      DM(0x2ddf04) = R4;
      R4 = DM(13, I3);
      R4 = LSHIFT R4 BY R11;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R12 = -0x8;
      F4 = FLOAT R4 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F4 = F4 * F12;
      DM(0x2ddf08) = R4;
      R4 = DM(14, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -8;
      DM(0x2ddf0c) = R4;
      R4 = DM(14, I3);
      R4 = LSHIFT R4 BY R11;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -8;
      DM(0x2ddf10) = R4;
      R4 = DM(15, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R12 = -0x8;
      F4 = FLOAT R4 BY R12;
      R12 = 0x42800000;                 // 64.0
      F4 = F4 - F12;
      R12 = 0x3c820821;                 // 0.01587301678955555
      F4 = F4 * F12;
      DM(0x2ddf14) = R4;
      R4 = DM(15, I3);
      R4 = LSHIFT R4 BY R11;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R12 = -0x8;
      F4 = FLOAT R4 BY R12;
      R12 = 0x42800000;                 // 64.0
      F4 = F4 - F12;
      R12 = 0x3c820821;                 // 0.01587301678955555
      F4 = F4 * F12;
      DM(0x2ddf18) = R4;
      R4 = DM(6, I3);
      R4 = LSHIFT R4 BY R11;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -8;
      R12 = 0xb;
      R4 = MIN(R4, R12);
      DM(0x2ddf1c) = R4;
      R4 = DM(16, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R12 = -0x8;
      F4 = FLOAT R4 BY R12;
      R12 = 0x42800000;                 // 64.0
      F4 = F4 - F12;
      DM(0x2ddf20) = R4;
      R4 = DM(8, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R12 = -0x8;
      F4 = FLOAT R4 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F4 = F4 * F12;
      DM(0x2ddf24) = R4;
      R4 = DM(19, I3);
      R4 = LSHIFT R4 BY R11;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -8;
      DM(0x2ddf28) = R4;
      R4 = DM(1, I3);
      R4 = LSHIFT R4 BY R11;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -8;
      DM(0x2ddf2c) = R4;
      R4 = DM(7, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R12 = -0x8;
      F4 = FLOAT R4 BY R12;
      R12 = 0x42800000;                 // 64.0
      F4 = F4 - F12;
      R12 = 0x3c75c28f;                 // 0.014999999664723873
      F4 = F4 * F12;
      DM(0x2ddf30) = R4;
      R4 = DM(9, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R12 = -0x8;
      F4 = FLOAT R4 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F4 = F4 * F12;
      DM(0x2ddf34) = R4;
      R4 = DM(16, I3);
      R4 = LSHIFT R4 BY R11;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R12 = -0x8;
      F4 = FLOAT R4 BY R12;
      R12 = 0x42800000;                 // 64.0
      F4 = F4 - F12;
      R12 = 0x3c75c28f;                 // 0.014999999664723873
      F4 = F4 * F12;
      DM(0x2ddf38) = R4;
      R4 = DM(17, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R12 = -0x8;
      F4 = FLOAT R4 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F4 = F4 * F12;
      DM(0x2ddf3c) = R4;
      R10 = 0x0;
      R12 = 0x25c564;
      R0 = R12 + R10;
      R12 = 0x2;
      R1 = R0 AND R12;
      R12 = -0x4;
      R0 = R0 AND R12;
      I1 = R0;
      R4 = DM(0, I1);
      R1 = PASS R1;
      IF EQ JUMP 0xbe3931;                   // -> wr_cycle_else_1.
      R4 = LSHIFT R4 BY -16;
.GLOBAL wr_cycle_else_1.;
wr_cycle_else_1.:
      R12 = 0xffff;
      R4 = R4 AND R12;
      R12 = 0x4b0;
      COMP(R4, R12);
      IF GE JUMP 0xbe393d;                   // -> wr_cycle_else_2.
      R4 = 0x3840;
.GLOBAL wr_cycle_else_2.;
wr_cycle_else_2.:
      R12 = 0xbb80;
      COMP(R4, R12);
      IF LE JUMP 0xbe3946;                   // -> wr_cycle_else_3.
      R4 = 0x3840;
.GLOBAL wr_cycle_else_3.;
wr_cycle_else_3.:
      R12 = 0x0;
      F4 = FLOAT R4 BY R12;
      DM(0x200bf000) = R4;
      R0 = DM(0x2dde9c);
      I2 = R0;
      R0 = DM(0, I2);                   // on
      R12 = 0x51f;
      COMP(R0, R12);
      IF EQ JUMP 0xbe3995;                   // -> wr_cycle_else_4.
      DM(0, I2) = R12;                  // on
      R0 = 0x0;
      DM(14, I2) = R0;
      DM(15, I2) = R0;
      DM(16, I2) = R0;
      DM(17, I2) = R0;
      DM(18, I2) = R0;
      DM(19, I2) = R0;
      DM(20, I2) = R0;
      DM(21, I2) = R0;
      DM(22, I2) = R0;
      DM(23, I2) = R0;
      DM(24, I2) = R0;
      DM(25, I2) = R0;
      DM(26, I2) = R0;
      DM(27, I2) = R0;
      R4 = DM(0x2ddee8);
      DM(15, I2) = R4;
      R4 = DM(0x2ddf08);
      DM(21, I2) = R4;
      R4 = DM(0x2dde80);
      R12 = 0x35ead7;
      R4 = R12 + R4;
      DM(18, I2) = R4;
      R12 = 0x617ab31;
      R4 = R12 + R4;
      DM(24, I2) = R4;
.GLOBAL wr_cycle_else_4.;
wr_cycle_else_4.:
      R4 = DM(0x2ddf28);
      R12 = 0x40;
      COMP(R4,R12);
      IF LT JUMP 0xbe3a44;                   // -> unsynced.
      R5 = DM(0x2ddee0);
      R4 = DM(0x2ddfd0);
      F4 = F4 + F5;
      R12 = 0x428a0000;                 // 69.0
      F4 = F4 - F12;
      R12 = 0x3daaaaab;                 // 0.0833333358168602
      F4 = F4 * F12;
      F15 = PASS F4;
      I12 = 0xbe39b4;                        // return address - 1: wr_cycle_ret_5. - 1
      JUMP 0xbe3fc2;                         // -> wr_cycle_sub_exp2.
.GLOBAL wr_cycle_ret_5.;
wr_cycle_ret_5.:
      F4 = PASS F15;
      R12 = 0x3c162fc9;                 // 0.009166666306555271
      F4 = F4 * F12;
      R12 = 0x3eeb851f;                 // 0.46000000834465027
      F4 = MIN(F4, F12);
      R12 = 0x4e800000;                 // 1073741824.0
      F4 = F4 * F12;
      R9 = TRUNC F4;
      DM(0x200bf03c) = R9;
      R12 = 0x3f800000;                 // 1.0
      F4 = MAX(F4, F12);
      F15 = PASS F4;
      I12 = 0xbe39d5;                        // return address - 1: wr_cycle_ret_6. - 1
      JUMP 0xbe3fed;                         // -> wr_cycle_sub_recip.
.GLOBAL wr_cycle_ret_6.;
wr_cycle_ret_6.:
      F4 = PASS F15;
      DM(0x200bf030) = R4;
      R5 = DM(0x2ddf00);
      R4 = DM(0x2ddfd0);
      F4 = F4 + F5;
      R12 = 0x428a0000;                 // 69.0
      F4 = F4 - F12;
      R12 = 0x3daaaaab;                 // 0.0833333358168602
      F4 = F4 * F12;
      F15 = PASS F4;
      I12 = 0xbe39f1;                        // return address - 1: wr_cycle_ret_7. - 1
      JUMP 0xbe3fc2;                         // -> wr_cycle_sub_exp2.
.GLOBAL wr_cycle_ret_7.;
wr_cycle_ret_7.:
      F4 = PASS F15;
      R12 = 0x3c162fc9;                 // 0.009166666306555271
      F4 = F4 * F12;
      R12 = 0x3eeb851f;                 // 0.46000000834465027
      F4 = MIN(F4, F12);
      R12 = 0x4e800000;                 // 1073741824.0
      F4 = F4 * F12;
      R5 = DM(0x200bf030);
      F6 = F4 * F5;
      R0 = DM(0x2dde9c);
      I2 = R0;
      R8 = DM(14, I2);
      R8 = LSHIFT R8 BY 2;
      R8 = LSHIFT R8 BY -2;
      R12 = 0x200bf040;
      I1 = R12;
      R9 = DM(0x200bf03c);
      R10 = 0x40000000;
      R12 = 0x0;
      LCNTR = 32, DO syncend UNTIL LCE;
      R8 = R8 + R9;
      R0 = R8 - R10;
      IF GE R8 = PASS R0;
      R1 = MAX(R0, R12);
      F1 = FLOAT R1 BY R12;
      F1 = F1 * F6;
      R1 = TRUNC F1;
      R0 = PASS R0;
      IF LT R1 = PASS R0;
syncend:
      DM(I1, M6) = F1;
      DM(0x200bf034) = R8;
.GLOBAL unsynced.;
unsynced.:
      R0 = DM(0x2ddfa8);
      I3 = R0;
      R0 = 0x0;
      R5 = 0x20;
.GLOBAL wr_cycle_loop_8.;
wr_cycle_loop_8.:
      DM(I3, M6) = F0;
      R5 = R5 - 1;
      IF NE JUMP 0xbe3a4d;                   // -> wr_cycle_loop_8.
      R0 = 0x0;
      DM(0x200bf004) = R0;
.GLOBAL osc.;
osc.:
      R0 = DM(0x200bf004);
      R2 = LSHIFT R0 BY 5;
      R12 = 0x2ddee0;
      R2 = R12 + R2;
      I4 = R2;
      R2 = LSHIFT R0 BY 3;
      R9 = LSHIFT R0 BY 4;
      R2 = R9 + R2;
      R9 = DM(0x2dde9c);
      R2 = R9 + R2;
      I2 = R2;
      R2 = LSHIFT R0 BY 3;
      R12 = 0x2ddf30;
      R2 = R12 + R2;
      I1 = R2;
      R7 = DM(0, I1);
      DM(0x200bf008) = R7;
      R7 = DM(1, I1);
      DM(0x200bf00c) = R7;
      R6 = DM(4, I4);
      R6 = LSHIFT R6 BY 3;
      R12 = 0x200e5100;
      R6 = R12 + R6;
      I1 = R6;
      R7 = DM(7, I4);
      R6 = DM(0, I1);
      R12 = 0x5;
      COMP(R7, R12);
      IF LT JUMP 0xbe3aa3;                   // -> wr_cycle_else_9.
      R6 = DM(1, I1);
      R4 = DM(0x200bf000);
      F6 = F6 * F4;
.GLOBAL wr_cycle_else_9.;
wr_cycle_else_9.:
      R4 = DM(17, I2);
      R0 = DM(0x2dde98);
      R0 = PASS R0;
      IF EQ JUMP 0xbe3aae;                   // -> wr_cycle_else_10.
      R4 = 0x0;
.GLOBAL wr_cycle_else_10.;
wr_cycle_else_10.:
      R3 = DM(18, I2);
      R0 = PASS R0;
      IF EQ JUMP 0xbe3ac4;                   // -> wr_cycle_else_11.
      DM(19, I2) = R3;
      R1 = LSHIFT R3 BY 13;
      R3 = R3 XOR R1;
      R1 = LSHIFT R3 BY -17;
      R3 = R3 XOR R1;
      R1 = LSHIFT R3 BY 5;
      R3 = R3 XOR R1;
      DM(18, I2) = R3;
.GLOBAL wr_cycle_else_11.;
wr_cycle_else_11.:
      R2 = DM(19, I2);
      R14 = PASS R3;
      F5 = F4 + F6;
      R12 = 0x5;
      COMP(R7, R12);
      IF LT JUMP 0xbe3aea;                   // -> wr_cycle_else_12.
      R12 = 0x3f800000;                 // 1.0
      COMP(F5, F12);
      IF LT JUMP 0xbe3ae7;                   // -> wr_cycle_else_13.
      F5 = F5 - F12;
      DM(19, I2) = R3;
      R1 = LSHIFT R3 BY 13;
      R3 = R3 XOR R1;
      R1 = LSHIFT R3 BY -17;
      R3 = R3 XOR R1;
      R1 = LSHIFT R3 BY 5;
      R3 = R3 XOR R1;
      DM(18, I2) = R3;
.GLOBAL wr_cycle_else_13.;
wr_cycle_else_13.:
      JUMP 0xbe3aef;                         // -> wr_cycle_fi_14.
.GLOBAL wr_cycle_else_12.;
wr_cycle_else_12.:
      R12 = 0x3f800000;                 // 1.0
      F5 = MIN(F5, F12);
.GLOBAL wr_cycle_fi_14.;
wr_cycle_fi_14.:
      DM(17, I2) = R5;
      R12 = 0xb;
      COMP(R7,R12);
      IF EQ JUMP 0xbe3b6d;                   // -> tablemod.
      R12 = 0x9;
      COMP(R7,R12);
      IF GE JUMP 0xbe3b52;                   // -> random.
      R12 = 0x7;
      COMP(R7,R12);
      IF EQ JUMP 0xbe3b40;                   // -> square.
      R12 = 0x2;
      COMP(R7,R12);
      IF EQ JUMP 0xbe3b31;                   // -> triangle.
      R12 = 0x6;
      COMP(R7,R12);
      IF EQ JUMP 0xbe3b31;                   // -> triangle.
      R12 = 0x3;
      COMP(R7,R12);
      IF EQ JUMP 0xbe3bf2;                   // -> shapeend.
      R12 = 0x8;
      COMP(R7,R12);
      IF EQ JUMP 0xbe3bf2;                   // -> shapeend.
      R12 = 0x4;
      COMP(R7,R12);
      IF EQ JUMP 0xbe3b2c;                   // -> expup.
      R12 = 0x3f800000;                 // 1.0
      F4 = F12 - F4;
      R12 = 0x0;
      COMP(R7,R12);
      IF NE JUMP 0xbe3bf2;                   // -> shapeend.
.GLOBAL expup.;
expup.:
      F4 = F4 * F4;
      F4 = F4 * F4;
      JUMP 0xbe3bf2;                         // -> shapeend.
.GLOBAL triangle.;
triangle.:
      R12 = 0x40000000;                 // 2.0
      F4 = F4 * F12;
      R12 = 0x3f800000;                 // 1.0
      F4 = F4 - F12;
      F4 = ABS F4;
      F4 = F12 - F4;
      JUMP 0xbe3bf2;                         // -> shapeend.
.GLOBAL square.;
square.:
      R12 = 0x3f000000;                 // 0.5
      COMP(F4, F12);
      IF GE JUMP 0xbe3b4d;                   // -> wr_cycle_else_15.
      R4 = 0x3f800000;                  // 1.0
      JUMP 0xbe3b4f;                         // -> wr_cycle_fi_16.
.GLOBAL wr_cycle_else_15.;
wr_cycle_else_15.:
      R4 = 0x0;
.GLOBAL wr_cycle_fi_16.;
wr_cycle_fi_16.:
      JUMP 0xbe3bf2;                         // -> shapeend.
.GLOBAL random.;
random.:
      R3 = LSHIFT R14 BY -1;
      R12 = -0x1f;
      F3 = FLOAT R3 BY R12;
      R12 = 0x9;
      COMP(R7, R12);
      IF NE JUMP 0xbe3b69;                   // -> wr_cycle_else_17.
      R2 = LSHIFT R2 BY -1;
      R12 = -0x1f;
      F2 = FLOAT R2 BY R12;
      F3 = F3 - F2;
      F3 = F3 * F4;
      F3 = F3 + F2;
.GLOBAL wr_cycle_else_17.;
wr_cycle_else_17.:
      R4 = PASS R3;
      JUMP 0xbe3bf2;                         // -> shapeend.
.GLOBAL tablemod.;
tablemod.:
      R0 = DM(0x200bf004);
      R0 = LSHIFT R0 BY 5;
      R12 = 0x2ddf08;
      R0 = R12 - R0;
      I1 = R0;
      R9 = DM(1, I1);
      R5 = DM(0, I1);
      R8 = LSHIFT R9 BY 3;
      R12 = 0x200e8c00;
      R8 = R8 + R12;
      I1 = R8;
      R10 = DM(0, I1);
      R10 = PASS R10;
      IF NE JUMP 0xbe3b92;                   // -> wr_cycle_else_18.
      R4 = 0x0;
      JUMP 0xbe3bf2;                         // -> shapeend.
.GLOBAL wr_cycle_else_18.;
wr_cycle_else_18.:
      R12 = 0x1;
      R10 = R10 - R12;
      R12 = 0x0;
      F6 = FLOAT R10 BY R12;
      F5 = F5 * F6;
      R0 = TRUNC F5;
      F6 = FLOAT R0 BY R12;
      F5 = F5 - F6;
      R12 = 0x1;
      R1 = R12 + R0;
      R1 = MIN(R1, R10);
      R9 = LSHIFT R9 BY 18;
      R12 = -0x76000000;
      R9 = R9 + R12;
      R12 = 0x45000000;                 // 2048.0
      F4 = F4 * F12;
      R2 = TRUNC F4;
      R12 = 0x7ff;
      R2 = R2 AND R12;
      R3 = LSHIFT R2 BY 4;
      R12 = 0x10;
      R3 = R3 AND R12;
      R3 = R12 - R3;
      R2 = LSHIFT R2 BY -1;
      R2 = LSHIFT R2 BY 2;
      R9 = R9 + R2;
      R0 = LSHIFT R0 BY 12;
      R0 = R9 + R0;
      I1 = R0;
      R0 = DM(0, I1);
      R0 = LSHIFT R0 BY R3;
      R12 = -0x10000;
      R0 = R0 AND R12;
      R12 = -0x20;
      F0 = FLOAT R0 BY R12;
      R1 = LSHIFT R1 BY 12;
      R1 = R9 + R1;
      I1 = R1;
      R1 = DM(0, I1);
      R1 = LSHIFT R1 BY R3;
      R12 = -0x10000;
      R1 = R1 AND R12;
      R12 = -0x20;
      F1 = FLOAT R1 BY R12;
      F1 = F1 - F0;
      F1 = F1 * F5;
      F4 = F0 + F1;
      R12 = 0x3f000000;                 // 0.5
      F4 = F4 + F12;
.GLOBAL shapeend.;
shapeend.:
      R5 = DM(1, I4);
      R6 = DM(5, I4);
      F6 = F6 * F4;
      F5 = F5 + F6;
      R12 = 0x0;                        // 0.0
      F5 = MAX(F5, F12);
      R12 = 0x3f800000;                 // 1.0
      F5 = MIN(F5, F12);
      DM(0x200bf010) = R5;
      R5 = DM(2, I4);
      R6 = DM(6, I4);
      F6 = F6 * F4;
      F5 = F5 + F6;
      R12 = 0x0;                        // 0.0
      F5 = MAX(F5, F12);
      R12 = 0x3f800000;                 // 1.0
      F5 = MIN(F5, F12);
      DM(0x200bf014) = R5;
      R9 = DM(3, I4);
      R8 = LSHIFT R9 BY 3;
      R12 = 0x200e8c00;
      R8 = R8 + R12;
      I1 = R8;
      R10 = DM(0, I1);
      R11 = DM(1, I1);
      R12 = 0x0;
      COMP(R10,R12);
      IF EQ JUMP 0xbe3ebc;                   // -> empty.
      R4 = DM(0x200bf010);
      R12 = 0x3f2147ae;                 // 0.6299999952316284
      F4 = F4 * F12;
      R14 = DM(16, I2);
      DM(16, I2) = R4;
      R0 = R4 OR R14;
      IF EQ JUMP 0xbe3ec0;                   // -> nextosc.
      F15 = F4 - F14;
      R12 = 0x3d000000;                 // 0.03125
      F15 = F15 * F12;
      DM(0x200bf018) = R14;
      DM(0x200bf01c) = R15;
      DM(0x200bf020) = R11;
      R12 = 0x1;
      R10 = R10 - R12;
      DM(0x200bf024) = R10;
      R4 = DM(0x200bf014);
      R6 = DM(15, I2);
      R7 = DM(0x200bf00c);
      R12 = -0x40820c4a;                // -0.9919999837875366
      F7 = F7 * F12;
      R12 = 0x3f800000;                 // 1.0
      F7 = F7 + F12;
      F7 = F7 * F7;
      R12 = 0x3b449ba6;                 // 0.003000000026077032
      F7 = MAX(F7, F12);
      F4 = F4 - F6;
      F4 = F4 * F7;
      F4 = F4 + F6;
      R12 = 0x0;                        // 0.0
      F4 = MAX(F4, F12);
      R12 = 0x3f800000;                 // 1.0
      F4 = MIN(F4, F12);
      DM(15, I2) = R4;
      R10 = DM(0x200bf024);
      R12 = 0x0;
      F6 = FLOAT R10 BY R12;
      F4 = F4 * F6;
      R0 = TRUNC F4;
      F6 = FLOAT R0 BY R12;
      F13 = F4 - F6;
      R12 = 0x1;
      R1 = R12 + R0;
      R1 = MIN(R1, R10);
      R9 = DM(3, I4);
      R9 = LSHIFT R9 BY 18;
      R12 = -0x76000000;
      R9 = R9 + R12;
      R2 = LSHIFT R0 BY 12;
      R2 = R9 + R2;
      DM(0x200bf028) = R2;
      R2 = LSHIFT R1 BY 12;
      R2 = R9 + R2;
      DM(0x200bf02c) = R2;
      R5 = DM(0, I4);
      R4 = DM(0x2ddfd0);
      F4 = F4 + F5;
      R12 = 0x428a0000;                 // 69.0
      F4 = F4 - F12;
      R12 = 0x3daaaaab;                 // 0.0833333358168602
      F4 = F4 * F12;
      F15 = PASS F4;
      I12 = 0xbe3cb6;                        // return address - 1: wr_cycle_ret_19. - 1
      JUMP 0xbe3fc2;                         // -> wr_cycle_sub_exp2.
.GLOBAL wr_cycle_ret_19.;
wr_cycle_ret_19.:
      F4 = PASS F15;
      R12 = 0x3c162fc9;                 // 0.009166666306555271
      F4 = F4 * F12;
      R12 = 0x3eeb851f;                 // 0.46000000834465027
      F4 = MIN(F4, F12);
      R12 = 0x4e800000;                 // 1073741824.0
      F4 = F4 * F12;
      R9 = TRUNC F4;
      R10 = DM(0x200bf028);
      R11 = DM(0x200bf02c);
      R14 = DM(0x200bf018);
      R15 = DM(0x200bf01c);
      R7 = DM(0x200bf008);
      R6 = DM(0x200bf020);
      R8 = DM(14, I2);
      R0 = DM(0x2ddfa8);
      I3 = R0;
      I4 = R0;
      R0 = DM(0x200bf004);
      R0 = PASS R0;
      IF NE JUMP 0xbe3ced;                   // -> wr_cycle_else_20.
      JUMP 0xbe3ddf;                         // -> free141.
.GLOBAL wr_cycle_else_20.;
wr_cycle_else_20.:
      R0 = DM(0x2ddf28);
      R12 = 0x40;
      COMP(R0,R12);
      IF LT JUMP 0xbe3ddf;                   // -> free141.
      R12 = 0x200bf040;
      I5 = R12;
      LCNTR = 32, DO wtend1 UNTIL LCE;
      R0 = LSHIFT R8 BY 2;
      R0 = LSHIFT R0 BY -1;
      R12 = -0x1f;
      F0 = FLOAT R0 BY R12;
      R12 = 0x3f800000;                 // 1.0
      F1 = F12 - F0;
      F1 = F1 * F0;
      F1 = F1 * F7;
      F0 = F0 + F1;
      R12 = 0x45000000;                 // 2048.0
      F0 = F0 * F12;
      R12 = 0x44ffffff;                 // 2047.9998779296875
      F0 = MIN(F0, F12);
      R1 = TRUNC F0;
      R12 = 0x0;
      F2 = FLOAT R1 BY R12;
      F0 = F0 - F2;
      R2 = LSHIFT R1 BY -1;
      R2 = LSHIFT R2 BY 2;
      R4 = R10 + R2;
      I1 = R4;
      R4 = DM(0, I1);
      R5 = R11 + R2;
      I1 = R5;
      R5 = DM(0, I1);
      R12 = 0x1;
      R1 = R1 AND R12;
      IF NE JUMP 0xbe3d64;                   // -> odd1.
      R1 = LSHIFT R4 BY 16;
      R3 = LSHIFT R5 BY 16;
      R12 = -0x10000;
      R4 = R4 AND R12;
      R5 = R5 AND R12;
      JUMP 0xbe3d91;                         // -> adjacent1.
.GLOBAL odd1.;
odd1.:
      R12 = -0x10000;
      R1 = R4 AND R12;
      R3 = R5 AND R12;
      R12 = 0x4;
      R2 = R12 + R2;
      R12 = 0xffc;
      R2 = R2 AND R12;
      R4 = R10 + R2;
      I1 = R4;
      R4 = DM(0, I1);
      R5 = R11 + R2;
      I1 = R5;
      R5 = DM(0, I1);
      R4 = LSHIFT R4 BY 16;
      R5 = LSHIFT R5 BY 16;
.GLOBAL adjacent1.;
adjacent1.:
      R12 = -0x1f;
      F1 = FLOAT R1 BY R12;
      F3 = FLOAT R3 BY R12;
      F3 = F3 - F1;
      F3 = F3 * F13;
      F1 = F1 + F3;
      F4 = FLOAT R4 BY R12;
      F5 = FLOAT R5 BY R12;
      F5 = F5 - F4;
      F5 = F5 * F13;
      F4 = F4 + F5;
      R2 = PASS R1;
      F4 = F4 - F2;
      F4 = F4 * F0;
      F4 = F4 + F2;
      F4 = F4 * F6;
      R8 = R8 + R9;
      R5 = DM(I5, M6);
      R5 = PASS R5;
      IF GE R8 = PASS R5;
      F14 = F14 + F15;
      F4 = F4 * F14;
      R1 = DM(I4, M6);
      F4 = F4 + F1;
wtend1:
      DM(I3, M6) = F4;
      JUMP 0xbe3eb7;                         // -> store141.
.GLOBAL free141.;
free141.:
      LCNTR = 32, DO wtend0 UNTIL LCE;
      R0 = LSHIFT R8 BY 2;
      R0 = LSHIFT R0 BY -1;
      R12 = -0x1f;
      F0 = FLOAT R0 BY R12;
      R12 = 0x3f800000;                 // 1.0
      F1 = F12 - F0;
      F1 = F1 * F0;
      F1 = F1 * F7;
      F0 = F0 + F1;
      R12 = 0x45000000;                 // 2048.0
      F0 = F0 * F12;
      R12 = 0x44ffffff;                 // 2047.9998779296875
      F0 = MIN(F0, F12);
      R1 = TRUNC F0;
      R12 = 0x0;
      F2 = FLOAT R1 BY R12;
      F0 = F0 - F2;
      R2 = LSHIFT R1 BY -1;
      R2 = LSHIFT R2 BY 2;
      R4 = R10 + R2;
      I1 = R4;
      R4 = DM(0, I1);
      R5 = R11 + R2;
      I1 = R5;
      R5 = DM(0, I1);
      R12 = 0x1;
      R1 = R1 AND R12;
      IF NE JUMP 0xbe3e48;                   // -> odd0.
      R1 = LSHIFT R4 BY 16;
      R3 = LSHIFT R5 BY 16;
      R12 = -0x10000;
      R4 = R4 AND R12;
      R5 = R5 AND R12;
      JUMP 0xbe3e75;                         // -> adjacent0.
.GLOBAL odd0.;
odd0.:
      R12 = -0x10000;
      R1 = R4 AND R12;
      R3 = R5 AND R12;
      R12 = 0x4;
      R2 = R12 + R2;
      R12 = 0xffc;
      R2 = R2 AND R12;
      R4 = R10 + R2;
      I1 = R4;
      R4 = DM(0, I1);
      R5 = R11 + R2;
      I1 = R5;
      R5 = DM(0, I1);
      R4 = LSHIFT R4 BY 16;
      R5 = LSHIFT R5 BY 16;
.GLOBAL adjacent0.;
adjacent0.:
      R12 = -0x1f;
      F1 = FLOAT R1 BY R12;
      F3 = FLOAT R3 BY R12;
      F3 = F3 - F1;
      F3 = F3 * F13;
      F1 = F1 + F3;
      F4 = FLOAT R4 BY R12;
      F5 = FLOAT R5 BY R12;
      F5 = F5 - F4;
      F5 = F5 * F13;
      F4 = F4 + F5;
      R2 = PASS R1;
      F4 = F4 - F2;
      F4 = F4 * F0;
      F4 = F4 + F2;
      F4 = F4 * F6;
      R8 = R8 + R9;
      F14 = F14 + F15;
      F4 = F4 * F14;
      R1 = DM(I4, M6);
      F4 = F4 + F1;
wtend0:
      DM(I3, M6) = F4;
.GLOBAL store141.;
store141.:
      DM(14, I2) = R8;
      JUMP 0xbe3ec0;                         // -> nextosc.
.GLOBAL empty.;
empty.:
      R0 = 0x0;
      DM(16, I2) = R0;
.GLOBAL nextosc.;
nextosc.:
      R0 = DM(0x200bf004);
      R0 = R0 + 1;
      DM(0x200bf004) = R0;
      R12 = 0x1;
      COMP(R0,R12);
      IF EQ JUMP 0xbe3a57;                   // -> osc.
      R0 = DM(0x2dde9c);
      I2 = R0;
      R4 = DM(0x2ddf28);
      R12 = 0x40;
      COMP(R4, R12);
      IF LT JUMP 0xbe3ee0;                   // -> wr_cycle_else_21.
      R8 = DM(0x200bf034);
      DM(14, I2) = R8;
.GLOBAL wr_cycle_else_21.;
wr_cycle_else_21.:
      R4 = DM(0x2ddf24);
      R12 = 0x3f000000;                 // 0.5
      F4 = F4 * F12;
      R14 = DM(27, I2);
      DM(27, I2) = R4;
      R0 = R4 OR R14;
      IF EQ JUMP 0xbe3fbf;                   // -> done.
      F15 = F4 - F14;
      R12 = 0x3d000000;                 // 0.03125
      F15 = F15 * F12;
      DM(0x200bf018) = R14;
      DM(0x200bf01c) = R15;
      R5 = DM(0x2ddf20);
      R12 = 0x0;                        // 0.0
      COMP(F5, F12);
      IF LE JUMP 0xbe3f09;                   // -> wr_cycle_else_22.
      R12 = 0x3f820821;                 // 1.0158730745315552
      F5 = F5 * F12;
.GLOBAL wr_cycle_else_22.;
wr_cycle_else_22.:
      R4 = DM(0x2ddfd0);
      F4 = F4 + F5;
      R12 = 0x428a0000;                 // 69.0
      F4 = F4 - F12;
      R12 = 0x3daaaaab;                 // 0.0833333358168602
      F4 = F4 * F12;
      F15 = PASS F4;
      I12 = 0xbe3f1c;                        // return address - 1: wr_cycle_ret_23. - 1
      JUMP 0xbe3fc2;                         // -> wr_cycle_sub_exp2.
.GLOBAL wr_cycle_ret_23.;
wr_cycle_ret_23.:
      F4 = PASS F15;
      R12 = 0x3c162fc9;                 // 0.009166666306555271
      F4 = F4 * F12;
      R12 = 0x3eeb851f;                 // 0.46000000834465027
      F4 = MIN(F4, F12);
      R0 = DM(0x2ddf2c);
      R0 = LSHIFT R0 BY -5;
      R12 = 0x2;
      COMP(R0, R12);
      IF GE JUMP 0xbe3f38;                   // -> wr_cycle_else_24.
      R12 = 0x1;
      R0 = R12 - R0;
.GLOBAL wr_cycle_else_24.;
wr_cycle_else_24.:
      R10 = LSHIFT R0 BY 9;
      R0 = LSHIFT R0 BY 2;
      R1 = R10 + R0;
      R12 = 0x200b5000;
      R10 = R12 + R1;
      R12 = 0x3cc7ae14;                 // 0.02437499910593033
      COMP(F4, F12);
      IF LE JUMP 0xbe3f4f;                   // -> wr_cycle_else_25.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_cycle_else_25.;
wr_cycle_else_25.:
      R12 = 0x3d47ae14;                 // 0.04874999821186066
      COMP(F4, F12);
      IF LE JUMP 0xbe3f59;                   // -> wr_cycle_else_26.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_cycle_else_26.;
wr_cycle_else_26.:
      R12 = 0x3dc7ae14;                 // 0.09749999642372131
      COMP(F4, F12);
      IF LE JUMP 0xbe3f63;                   // -> wr_cycle_else_27.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_cycle_else_27.;
wr_cycle_else_27.:
      R12 = 0x3e47ae14;                 // 0.19499999284744263
      COMP(F4, F12);
      IF LE JUMP 0xbe3f6d;                   // -> wr_cycle_else_28.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_cycle_else_28.;
wr_cycle_else_28.:
      R12 = 0x4f800000;                 // 4294967296.0
      F4 = F4 * F12;
      R9 = TRUNC F4;
      R8 = DM(26, I2);
      R14 = DM(0x200bf018);
      R15 = DM(0x200bf01c);
      R0 = DM(0x2ddfa8);
      I3 = R0;
      I4 = R0;
      R12 = -0x19;
      LCNTR = 32, DO subend UNTIL LCE;
      R0 = LSHIFT R8 BY -25;
      R0 = LSHIFT R0 BY 2;
      R1 = LSHIFT R8 BY 7;
      R1 = LSHIFT R1 BY -7;
      F1 = FLOAT R1 BY R12;
      R3 = R10 + R0;
      I1 = R3;
      R2 = DM(0, I1);
      R3 = DM(1, I1);
      F3 = F3 - F2;
      F3 = F3 * F1;
      F2 = F2 + F3;
      R8 = R8 + R9;
      F14 = F14 + F15;
      F2 = F2 * F14;
      R1 = DM(I4, M6);
      F2 = F2 + F1;
subend:
      DM(I3, M6) = F2;
      DM(26, I2) = R8;
.GLOBAL done.;
done.:
      JUMP 0xbe12bf;                    // normal output
.GLOBAL wr_cycle_sub_exp2.;
wr_cycle_sub_exp2.:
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
.GLOBAL wr_cycle_sub_recip.;
wr_cycle_sub_recip.:
      R12 = 0x7ef311c7;
      R14 = R12 - R15;
      F13 = F15 * F14;
      R12 = 0x40000000;                 // 2.0
      F13 = F12 - F13;
      F14 = F14 * F13;
      F13 = F15 * F14;
      F13 = F12 - F13;
      F14 = F14 * F13;
      F13 = F15 * F14;
      F13 = F12 - F13;
      F14 = F14 * F13;
      F15 = PASS F14;
      JUMP (M14, I12);
.cycle..end:
      .type cycle.,STT_FUNC;
