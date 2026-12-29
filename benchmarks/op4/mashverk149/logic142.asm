.SECTION/PM seg_pmco;
.GLOBAL logic142.;
logic142.:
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
      R4 = LSHIFT R4 BY -12;
      DM(0x200bf004) = R4;
      R4 = DM(6, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -12;
      DM(0x200bf008) = R4;
      R4 = DM(7, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -13;
      DM(0x200bf00c) = R4;
      R4 = DM(8, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -13;
      DM(0x200bf010) = R4;
      R4 = DM(8, I3);
      R4 = LSHIFT R4 BY R11;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -13;
      DM(0x200bf014) = R4;
      R4 = DM(9, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -12;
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
      R12 = 0x58d;
      COMP(R0, R12);
      IF EQ JUMP 0xbf3f01;                   // -> wr_logic142_else_1.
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
      R4 = 0x42ff0000;                  // 127.5
      DM(18, I2) = R4;
      R4 = 0x2b000000;
      DM(15, I2) = R4;
.GLOBAL wr_logic142_else_1.;
wr_logic142_else_1.:
      R4 = DM(0x2ddfd0);
      R5 = DM(0x200bf000);
      F4 = F4 + F5;
      R12 = 0x428a0000;                 // 69.0
      F4 = F4 - F12;
      R12 = 0x3daaaaab;                 // 0.0833333358168602
      F4 = F4 * F12;
      F15 = PASS F4;
      I12 = 0xbf3f17;                        // return address - 1: wr_logic142_ret_2. - 1
      JUMP 0xbf414e;                         // -> wr_logic142_sub_exp2.
.GLOBAL wr_logic142_ret_2.;
wr_logic142_ret_2.:
      F4 = PASS F15;
      R12 = 0x3c162fc9;                 // 0.009166666306555271
      F4 = F4 * F12;
      DM(0x200bf020) = R4;
      R4 = DM(0x200bf020);
      R3 = DM(0x200bf004);
      R5 = 0x3f800000;                  // 1.0
      R12 = 0x1;
      COMP(R3, R12);
      IF NE JUMP 0xbf3f33;                   // -> wr_logic142_else_3.
      R5 = 0x3f000000;                  // 0.5
.GLOBAL wr_logic142_else_3.;
wr_logic142_else_3.:
      R12 = 0x2;
      COMP(R3, R12);
      IF NE JUMP 0xbf3f3c;                   // -> wr_logic142_else_4.
      R5 = 0x3eaaaaab;                  // 0.3333333432674408
.GLOBAL wr_logic142_else_4.;
wr_logic142_else_4.:
      R12 = 0x3;
      COMP(R3, R12);
      IF NE JUMP 0xbf3f45;                   // -> wr_logic142_else_5.
      R5 = 0x3e800000;                  // 0.25
.GLOBAL wr_logic142_else_5.;
wr_logic142_else_5.:
      R12 = 0x4;
      COMP(R3, R12);
      IF NE JUMP 0xbf3f4e;                   // -> wr_logic142_else_6.
      R5 = 0x3e4ccccd;                  // 0.20000000298023224
.GLOBAL wr_logic142_else_6.;
wr_logic142_else_6.:
      R12 = 0x5;
      COMP(R3, R12);
      IF NE JUMP 0xbf3f57;                   // -> wr_logic142_else_7.
      R5 = 0x3e2aaaab;                  // 0.1666666716337204
.GLOBAL wr_logic142_else_7.;
wr_logic142_else_7.:
      R12 = 0x6;
      COMP(R3, R12);
      IF NE JUMP 0xbf3f60;                   // -> wr_logic142_else_8.
      R5 = 0x3e124925;                  // 0.1428571492433548
.GLOBAL wr_logic142_else_8.;
wr_logic142_else_8.:
      R12 = 0x7;
      COMP(R3, R12);
      IF NE JUMP 0xbf3f69;                   // -> wr_logic142_else_9.
      R5 = 0x3e000000;                  // 0.125
.GLOBAL wr_logic142_else_9.;
wr_logic142_else_9.:
      F4 = F4 * F5;
      R10 = 0x200b5000;
      R12 = 0x3ccccccd;                 // 0.02500000037252903
      COMP(F4, F12);
      IF LE JUMP 0xbf3f77;                   // -> wr_logic142_else_10.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_logic142_else_10.;
wr_logic142_else_10.:
      R12 = 0x3d4ccccd;                 // 0.05000000074505806
      COMP(F4, F12);
      IF LE JUMP 0xbf3f81;                   // -> wr_logic142_else_11.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_logic142_else_11.;
wr_logic142_else_11.:
      R12 = 0x3dcccccd;                 // 0.10000000149011612
      COMP(F4, F12);
      IF LE JUMP 0xbf3f8b;                   // -> wr_logic142_else_12.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_logic142_else_12.;
wr_logic142_else_12.:
      R12 = 0x3e4ccccd;                 // 0.20000000298023224
      COMP(F4, F12);
      IF LE JUMP 0xbf3f95;                   // -> wr_logic142_else_13.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_logic142_else_13.;
wr_logic142_else_13.:
      R3 = DM(0x200bf010);
      R0 = LSHIFT R3 BY 9;
      R3 = LSHIFT R3 BY 2;
      R10 = R10 + R0;
      R10 = R10 + R3;
      R12 = 0x3eeb851f;                 // 0.46000000834465027
      F4 = MIN(F4, F12);
      R12 = 0x4f800000;                 // 4294967296.0
      F4 = F4 * F12;
      R9 = TRUNC F4;
      R8 = DM(14, I2);
      R0 = DM(0x2ddfa8);
      I3 = R0;
      R12 = -0x19;
      R14 = 0x42feff7d;                 // 127.4990005493164
      R15 = 0x42ff0000;                 // 127.5
      LCNTR = 32, DO logic142rank0 UNTIL LCE;
      R0 = LSHIFT R8 BY -25;
      R0 = LSHIFT R0 BY 2;
      R3 = R10 + R0;
      I1 = R3;
      R1 = FEXT R8 BY 0:25;
      F1 = FLOAT R1 BY R12, R2 = DM(0, I1);
      R8 = R8 + R9, R3 = DM(1, I1);
      F3 = F3 - F2;
      F3 = F3 * F1;
      F2 = F2 + F3;
      F2 = F2 * F14;
      F2 = F2 + F15;
      R2 = TRUNC F2;
logic142rank0:
      DM(I3, M6) = F2;
      DM(14, I2) = R8;
      R4 = DM(0x200bf020);
      R3 = DM(0x200bf008);
      R5 = 0x3f800000;                  // 1.0
      R12 = 0x1;
      COMP(R3, R12);
      IF NE JUMP 0xbf3ffb;                   // -> wr_logic142_else_14.
      R5 = 0x3f000000;                  // 0.5
.GLOBAL wr_logic142_else_14.;
wr_logic142_else_14.:
      R12 = 0x2;
      COMP(R3, R12);
      IF NE JUMP 0xbf4004;                   // -> wr_logic142_else_15.
      R5 = 0x3eaaaaab;                  // 0.3333333432674408
.GLOBAL wr_logic142_else_15.;
wr_logic142_else_15.:
      R12 = 0x3;
      COMP(R3, R12);
      IF NE JUMP 0xbf400d;                   // -> wr_logic142_else_16.
      R5 = 0x3e800000;                  // 0.25
.GLOBAL wr_logic142_else_16.;
wr_logic142_else_16.:
      R12 = 0x4;
      COMP(R3, R12);
      IF NE JUMP 0xbf4016;                   // -> wr_logic142_else_17.
      R5 = 0x3e4ccccd;                  // 0.20000000298023224
.GLOBAL wr_logic142_else_17.;
wr_logic142_else_17.:
      R12 = 0x5;
      COMP(R3, R12);
      IF NE JUMP 0xbf401f;                   // -> wr_logic142_else_18.
      R5 = 0x3e2aaaab;                  // 0.1666666716337204
.GLOBAL wr_logic142_else_18.;
wr_logic142_else_18.:
      R12 = 0x6;
      COMP(R3, R12);
      IF NE JUMP 0xbf4028;                   // -> wr_logic142_else_19.
      R5 = 0x3e124925;                  // 0.1428571492433548
.GLOBAL wr_logic142_else_19.;
wr_logic142_else_19.:
      R12 = 0x7;
      COMP(R3, R12);
      IF NE JUMP 0xbf4031;                   // -> wr_logic142_else_20.
      R5 = 0x3e000000;                  // 0.125
.GLOBAL wr_logic142_else_20.;
wr_logic142_else_20.:
      F4 = F4 * F5;
      R10 = 0x200b5000;
      R12 = 0x3ccccccd;                 // 0.02500000037252903
      COMP(F4, F12);
      IF LE JUMP 0xbf403f;                   // -> wr_logic142_else_21.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_logic142_else_21.;
wr_logic142_else_21.:
      R12 = 0x3d4ccccd;                 // 0.05000000074505806
      COMP(F4, F12);
      IF LE JUMP 0xbf4049;                   // -> wr_logic142_else_22.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_logic142_else_22.;
wr_logic142_else_22.:
      R12 = 0x3dcccccd;                 // 0.10000000149011612
      COMP(F4, F12);
      IF LE JUMP 0xbf4053;                   // -> wr_logic142_else_23.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_logic142_else_23.;
wr_logic142_else_23.:
      R12 = 0x3e4ccccd;                 // 0.20000000298023224
      COMP(F4, F12);
      IF LE JUMP 0xbf405d;                   // -> wr_logic142_else_24.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_logic142_else_24.;
wr_logic142_else_24.:
      R3 = DM(0x200bf014);
      R0 = LSHIFT R3 BY 9;
      R3 = LSHIFT R3 BY 2;
      R10 = R10 + R0;
      R10 = R10 + R3;
      R12 = 0x3eeb851f;                 // 0.46000000834465027
      F4 = MIN(F4, F12);
      R12 = 0x4f800000;                 // 4294967296.0
      F4 = F4 * F12;
      R9 = TRUNC F4;
      R8 = DM(15, I2);
      R0 = 0x200bf040;
      I3 = R0;
      R12 = -0x19;
      R14 = 0x42feff7d;                 // 127.4990005493164
      R15 = 0x42ff0000;                 // 127.5
      LCNTR = 32, DO logic142rank1 UNTIL LCE;
      R0 = LSHIFT R8 BY -25;
      R0 = LSHIFT R0 BY 2;
      R3 = R10 + R0;
      I1 = R3;
      R1 = FEXT R8 BY 0:25;
      F1 = FLOAT R1 BY R12, R2 = DM(0, I1);
      R8 = R8 + R9, R3 = DM(1, I1);
      F3 = F3 - F2;
      F3 = F3 * F1;
      F2 = F2 + F3;
      F2 = F2 * F14;
      F2 = F2 + F15;
      R2 = TRUNC F2;
logic142rank1:
      DM(I3, M6) = F2;
      DM(15, I2) = R8;
      R3 = DM(0x200bf00c);
      R8 = 0x0;
      R9 = 0xff;
      R10 = 0x0;
      R12 = 0x0;
      COMP(R3, R12);
      IF NE JUMP 0xbf40c4;                   // -> wr_logic142_else_25.
      R8 = 0xff;
      R9 = 0x0;
.GLOBAL wr_logic142_else_25.;
wr_logic142_else_25.:
      R12 = 0x2;
      COMP(R3, R12);
      IF NE JUMP 0xbf40cc;                   // -> wr_logic142_else_26.
      R8 = 0xff;
.GLOBAL wr_logic142_else_26.;
wr_logic142_else_26.:
      R12 = 0x3;
      COMP(R3, R12);
      IF NE JUMP 0xbf40d4;                   // -> wr_logic142_else_27.
      R10 = 0xff;
.GLOBAL wr_logic142_else_27.;
wr_logic142_else_27.:
      R11 = DM(0x200bf018);
      R12 = 0x8;
      R12 = R11 - R12;
      R5 = DM(0x200bf01c);
      R4 = 0x3b96bb99;                  // 0.004600000102072954
      F5 = F5 * F4;
      R14 = DM(17, I2);
      F15 = F5 - F14;
      R0 = 0x3d000000;                  // 0.03125
      F15 = F15 * F0;
      DM(17, I2) = R5;
      R6 = DM(18, I2);
      R7 = DM(19, I2);
      R0 = 0x200bf040;
      I1 = R0;
      R0 = DM(0x2ddfa8);
      I3 = R0;
      R13 = 0x3b83126f;                 // 0.004000000189989805
      R5 = 0x3f47ae14;                  // 0.7799999713897705
      R4 = 0x0;
      LCNTR = 32, DO logic142boolean UNTIL LCE;
      R1 = DM(I1, M6);
      R0 = DM(0, I3);
      R2 = LSHIFT R1 BY R11;
      R3 = LSHIFT R1 BY R12;
      R2 = R2 OR R3;
      R1 = FEXT R2 BY 0:8;
      R2 = R0 XOR R1;
      R3 = R0 AND R1;
      R2 = R2 AND R8;
      R3 = R3 AND R9;
      R2 = R2 XOR R3;
      R2 = R2 XOR R10;
      F2 = FLOAT R2 BY R4;
      F14 = F14 + F15;
      F3 = F2 - F6;
      F0 = F3 * F13;
      F6 = F6 + F0;
      F3 = F3 - F7;
      F3 = F3 * F5;
      F7 = F7 + F3;
      F2 = F7 * F14;
logic142boolean:
      DM(I3, M6) = F2;
      DM(18, I2) = R6;
      DM(19, I2) = R7;
      JUMP 0xbe12bf;                    // normal output
.GLOBAL wr_logic142_sub_exp2.;
wr_logic142_sub_exp2.:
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
.logic142..end:
      .type logic142.,STT_FUNC;
