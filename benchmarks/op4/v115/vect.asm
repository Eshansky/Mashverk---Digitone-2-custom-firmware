.SECTION/PM seg_pmco;
.GLOBAL vect.;
vect.:
      R12 = 0xb;
      COMP(R0,R12);
      IF LT JUMP 0xbe12c2;              // legacy
      IF EQ JUMP 0xbdc000;              // twin
      R12 = 0xd;
      COMP(R0,R12);
      IF EQ JUMP 0xbf3000;              // spectral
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
      DM(0x200e9000) = R4;
      R4 = DM(5, I3);
      R4 = LSHIFT R4 BY R11;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -8;
      R12 = 0x0;
      F4 = FLOAT R4 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F4 = F4 * F12;
      DM(0x200e9004) = R4;
      R4 = DM(6, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -8;
      R12 = 0x0;
      F4 = FLOAT R4 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F4 = F4 * F12;
      DM(0x200e9008) = R4;
      R4 = DM(7, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -8;
      R12 = 0x0;
      F4 = FLOAT R4 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F4 = F4 * F12;
      DM(0x200e900c) = R4;
      R4 = DM(8, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -8;
      R12 = 0x0;
      F4 = FLOAT R4 BY R12;
      DM(0x200e9010) = R4;
      R4 = DM(8, I3);
      R4 = LSHIFT R4 BY R11;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -8;
      R12 = 0x0;
      F4 = FLOAT R4 BY R12;
      DM(0x200e9014) = R4;
      R4 = DM(9, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -8;
      R12 = 0x0;
      F4 = FLOAT R4 BY R12;
      DM(0x200e9018) = R4;
      R4 = DM(9, I3);
      R4 = LSHIFT R4 BY R11;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -8;
      R12 = 0x0;
      F4 = FLOAT R4 BY R12;
      DM(0x200e901c) = R4;
      R4 = DM(10, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -8;
      R12 = 0x0;
      F4 = FLOAT R4 BY R12;
      R12 = 0x3ec18306;                 // 0.3779527544975281
      F4 = F4 * F12;
      R12 = 0x3f000000;                 // 0.5
      F4 = F4 + F12;
      R4 = TRUNC F4;
      R12 = 0x0;
      F4 = FLOAT R4 BY R12;
      R12 = 0x41c00000;                 // 24.0
      F4 = F4 - F12;
      DM(0x200e9020) = R4;
      R4 = DM(10, I3);
      R4 = LSHIFT R4 BY R11;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -8;
      R12 = 0x0;
      F4 = FLOAT R4 BY R12;
      R12 = 0x3ec18306;                 // 0.3779527544975281
      F4 = F4 * F12;
      R12 = 0x3f000000;                 // 0.5
      F4 = F4 + F12;
      R4 = TRUNC F4;
      R12 = 0x0;
      F4 = FLOAT R4 BY R12;
      R12 = 0x41c00000;                 // 24.0
      F4 = F4 - F12;
      DM(0x200e9024) = R4;
      R4 = DM(11, I3);
      R4 = LSHIFT R4 BY R11;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -8;
      R12 = 0x0;
      F4 = FLOAT R4 BY R12;
      R12 = 0x3ec18306;                 // 0.3779527544975281
      F4 = F4 * F12;
      R12 = 0x3f000000;                 // 0.5
      F4 = F4 + F12;
      R4 = TRUNC F4;
      R12 = 0x0;
      F4 = FLOAT R4 BY R12;
      R12 = 0x41c00000;                 // 24.0
      F4 = F4 - F12;
      DM(0x200e9028) = R4;
      R4 = DM(12, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -8;
      R12 = 0x0;
      F4 = FLOAT R4 BY R12;
      R12 = 0x3ec18306;                 // 0.3779527544975281
      F4 = F4 * F12;
      R12 = 0x3f000000;                 // 0.5
      F4 = F4 + F12;
      R4 = TRUNC F4;
      R12 = 0x0;
      F4 = FLOAT R4 BY R12;
      R12 = 0x41c00000;                 // 24.0
      F4 = F4 - F12;
      DM(0x200e902c) = R4;
      R4 = DM(12, I3);
      R4 = LSHIFT R4 BY R11;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -8;
      R12 = 0x0;
      F4 = FLOAT R4 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F4 = F4 * F12;
      DM(0x200e9030) = R4;
      R4 = DM(13, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -8;
      R12 = 0x0;
      F4 = FLOAT R4 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F4 = F4 * F12;
      DM(0x200e9034) = R4;
      R4 = DM(13, I3);
      R4 = LSHIFT R4 BY R11;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -8;
      R12 = 0x0;
      F4 = FLOAT R4 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F4 = F4 * F12;
      DM(0x200e9038) = R4;
      R4 = DM(14, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -8;
      R12 = 0x0;
      F4 = FLOAT R4 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F4 = F4 * F12;
      DM(0x200e903c) = R4;
      R0 = DM(0x2dde9c);
      I2 = R0;
      R0 = DM(0, I2);                   // on
      R12 = 0x47f;
      COMP(R0, R12);
      IF EQ JUMP 0xbf2209;                   // -> wr_vect_else_1.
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
.GLOBAL wr_vect_else_1.;
wr_vect_else_1.:
      R4 = DM(0x2ddfd0);
      R12 = DM(0x200e9000);
      F4 = F4 + F12;
      R12 = 0x428a0000;                 // 69.0
      F4 = F4 - F12;
      R12 = 0x3daaaaab;                 // 0.0833333358168602
      F4 = F4 * F12;
      DM(0x200e9040) = R4;
      R4 = DM(0x200e900c);
      R12 = -0x41d1eb85;                // -0.17000000178813934
      F4 = F4 * F12;
      R12 = DM(0x200e9020);
      F4 = F4 + F12;
      R12 = 0x3daaaaab;                 // 0.0833333358168602
      F4 = F4 * F12;
      R12 = DM(0x200e9040);
      F4 = F4 + F12;
      F15 = PASS F4;
      I12 = 0xbf2235;                        // return address - 1: wr_vect_ret_2. - 1
      JUMP 0xbf2671;                         // -> wr_vect_sub_exp2.
.GLOBAL wr_vect_ret_2.;
wr_vect_ret_2.:
      F4 = PASS F15;
      R12 = 0x3c162fc9;                 // 0.009166666306555271
      F4 = F4 * F12;
      R5 = DM(0x200e9004);
      R6 = DM(0x200e9008);
      R12 = 0x3f800000;                 // 1.0
      F5 = F12 - F5;
      F6 = F12 - F6;
      F5 = F5 * F6;
      R12 = DM(0x200e9030);
      F5 = F5 * F12;
      R12 = 0x3f051eb8;                 // 0.5199999809265137
      F5 = F5 * F12;
      R13 = DM(0x200e9010);
      R10 = 0x200b5000;
      R12 = 0x3cc7ae14;                 // 0.02437499910593033
      COMP(F4, F12);
      IF LE JUMP 0xbf2262;                   // -> wr_vect_else_3.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_vect_else_3.;
wr_vect_else_3.:
      R12 = 0x3d47ae14;                 // 0.04874999821186066
      COMP(F4, F12);
      IF LE JUMP 0xbf226c;                   // -> wr_vect_else_4.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_vect_else_4.;
wr_vect_else_4.:
      R12 = 0x3dc7ae14;                 // 0.09749999642372131
      COMP(F4, F12);
      IF LE JUMP 0xbf2276;                   // -> wr_vect_else_5.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_vect_else_5.;
wr_vect_else_5.:
      R12 = 0x3e47ae14;                 // 0.19499999284744263
      COMP(F4, F12);
      IF LE JUMP 0xbf2280;                   // -> wr_vect_else_6.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_vect_else_6.;
wr_vect_else_6.:
      R12 = 0x42280000;                 // 42.0
      COMP(F13, F12);
      IF LT JUMP 0xbf228e;                   // -> wr_vect_else_7.
      R12 = 0x42280000;                 // 42.0
      F13 = F13 - F12;
      R12 = 0x204;
      R10 = R10 + R12;
.GLOBAL wr_vect_else_7.;
wr_vect_else_7.:
      R12 = 0x42280000;                 // 42.0
      COMP(F13, F12);
      IF LT JUMP 0xbf22a0;                   // -> wr_vect_else_8.
      R12 = 0x42280000;                 // 42.0
      F13 = F13 - F12;
      R12 = 0x204;
      R10 = R10 + R12;
      R12 = 0x3f7a0be8;                 // 0.9767441749572754
      F13 = F13 * F12;
.GLOBAL wr_vect_else_8.;
wr_vect_else_8.:
      R12 = 0x3cc30c31;                 // 0.02380952425301075
      F13 = F13 * F12;
      R12 = 0x204;
      R11 = R10 + R12;
      R12 = 0x3ef5c28f;                 // 0.47999998927116394
      F6 = F12 - F4;
      R12 = 0x41649249;                 // 14.285714149475098
      F6 = F6 * F12;
      R12 = 0x0;                        // 0.0
      F6 = MAX(F6, F12);
      R12 = 0x3f800000;                 // 1.0
      F6 = MIN(F6, F12);
      F5 = F5 * F6;
      R12 = 0x3ef5c28f;                 // 0.47999998927116394
      F4 = MIN(F4, F12);
      R12 = 0x4f800000;                 // 4294967296.0
      F4 = F4 * F12;
      R9 = TRUNC F4;
      R8 = DM(14, I2);
      R14 = DM(22, I2);
      DM(22, I2) = R5;
      F15 = F5 - F14;
      R12 = 0x3d000000;                 // 0.03125
      F15 = F15 * F12;
      R0 = 0x2e5300;
      I4 = R0;
      R12 = -0x19;
      LCNTR = 32, DO vectend0 UNTIL LCE;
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
      R3 = R11 + R0;
      I1 = R3;
      R5 = DM(0, I1);
      R3 = DM(1, I1);
      F3 = F3 - F5;
      F3 = F3 * F1;
      F5 = F5 + F3;
      F5 = F5 - F2;
      F5 = F5 * F13;
      F2 = F2 + F5;
      R8 = R8 + R9;
      F14 = F14 + F15;
      F2 = F2 * F14;
vectend0:
      DM(I4, M6) = F2;
      DM(14, I2) = R8;
      R4 = DM(0x200e900c);
      R12 = 0x3da3d70a;                 // 0.07999999821186066
      F4 = F4 * F12;
      R12 = DM(0x200e9024);
      F4 = F4 + F12;
      R12 = 0x3daaaaab;                 // 0.0833333358168602
      F4 = F4 * F12;
      R12 = DM(0x200e9040);
      F4 = F4 + F12;
      F15 = PASS F4;
      I12 = 0xbf2346;                        // return address - 1: wr_vect_ret_9. - 1
      JUMP 0xbf2671;                         // -> wr_vect_sub_exp2.
.GLOBAL wr_vect_ret_9.;
wr_vect_ret_9.:
      F4 = PASS F15;
      R12 = 0x3c162fc9;                 // 0.009166666306555271
      F4 = F4 * F12;
      R5 = DM(0x200e9004);
      R6 = DM(0x200e9008);
      R12 = 0x3f800000;                 // 1.0
      F6 = F12 - F6;
      F5 = F5 * F6;
      R12 = DM(0x200e9034);
      F5 = F5 * F12;
      R12 = 0x3f051eb8;                 // 0.5199999809265137
      F5 = F5 * F12;
      R13 = DM(0x200e9014);
      R10 = 0x200b5000;
      R12 = 0x3cc7ae14;                 // 0.02437499910593033
      COMP(F4, F12);
      IF LE JUMP 0xbf2371;                   // -> wr_vect_else_10.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_vect_else_10.;
wr_vect_else_10.:
      R12 = 0x3d47ae14;                 // 0.04874999821186066
      COMP(F4, F12);
      IF LE JUMP 0xbf237b;                   // -> wr_vect_else_11.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_vect_else_11.;
wr_vect_else_11.:
      R12 = 0x3dc7ae14;                 // 0.09749999642372131
      COMP(F4, F12);
      IF LE JUMP 0xbf2385;                   // -> wr_vect_else_12.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_vect_else_12.;
wr_vect_else_12.:
      R12 = 0x3e47ae14;                 // 0.19499999284744263
      COMP(F4, F12);
      IF LE JUMP 0xbf238f;                   // -> wr_vect_else_13.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_vect_else_13.;
wr_vect_else_13.:
      R12 = 0x42280000;                 // 42.0
      COMP(F13, F12);
      IF LT JUMP 0xbf239d;                   // -> wr_vect_else_14.
      R12 = 0x42280000;                 // 42.0
      F13 = F13 - F12;
      R12 = 0x204;
      R10 = R10 + R12;
.GLOBAL wr_vect_else_14.;
wr_vect_else_14.:
      R12 = 0x42280000;                 // 42.0
      COMP(F13, F12);
      IF LT JUMP 0xbf23af;                   // -> wr_vect_else_15.
      R12 = 0x42280000;                 // 42.0
      F13 = F13 - F12;
      R12 = 0x204;
      R10 = R10 + R12;
      R12 = 0x3f7a0be8;                 // 0.9767441749572754
      F13 = F13 * F12;
.GLOBAL wr_vect_else_15.;
wr_vect_else_15.:
      R12 = 0x3cc30c31;                 // 0.02380952425301075
      F13 = F13 * F12;
      R12 = 0x204;
      R11 = R10 + R12;
      R12 = 0x3ef5c28f;                 // 0.47999998927116394
      F6 = F12 - F4;
      R12 = 0x41649249;                 // 14.285714149475098
      F6 = F6 * F12;
      R12 = 0x0;                        // 0.0
      F6 = MAX(F6, F12);
      R12 = 0x3f800000;                 // 1.0
      F6 = MIN(F6, F12);
      F5 = F5 * F6;
      R12 = 0x3ef5c28f;                 // 0.47999998927116394
      F4 = MIN(F4, F12);
      R12 = 0x4f800000;                 // 4294967296.0
      F4 = F4 * F12;
      R9 = TRUNC F4;
      R8 = DM(15, I2);
      R14 = DM(23, I2);
      DM(23, I2) = R5;
      F15 = F5 - F14;
      R12 = 0x3d000000;                 // 0.03125
      F15 = F15 * F12;
      R0 = 0x2e5300;
      I4 = R0;
      R12 = -0x19;
      LCNTR = 32, DO vectend1 UNTIL LCE;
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
      R3 = R11 + R0;
      I1 = R3;
      R5 = DM(0, I1);
      R3 = DM(1, I1);
      F3 = F3 - F5;
      F3 = F3 * F1;
      F5 = F5 + F3;
      F5 = F5 - F2;
      F5 = F5 * F13;
      F2 = F2 + F5;
      R8 = R8 + R9;
      F14 = F14 + F15;
      F2 = F2 * F14;
      R6 = DM(0, I4);
      F2 = F2 + F6;
vectend1:
      DM(I4, M6) = F2;
      DM(15, I2) = R8;
      R4 = DM(0x200e900c);
      R12 = -0x425c28f6;                // -0.07999999821186066
      F4 = F4 * F12;
      R12 = DM(0x200e9028);
      F4 = F4 + F12;
      R12 = 0x3daaaaab;                 // 0.0833333358168602
      F4 = F4 * F12;
      R12 = DM(0x200e9040);
      F4 = F4 + F12;
      F15 = PASS F4;
      I12 = 0xbf245b;                        // return address - 1: wr_vect_ret_16. - 1
      JUMP 0xbf2671;                         // -> wr_vect_sub_exp2.
.GLOBAL wr_vect_ret_16.;
wr_vect_ret_16.:
      F4 = PASS F15;
      R12 = 0x3c162fc9;                 // 0.009166666306555271
      F4 = F4 * F12;
      R5 = DM(0x200e9004);
      R6 = DM(0x200e9008);
      R12 = 0x3f800000;                 // 1.0
      F5 = F12 - F5;
      F5 = F5 * F6;
      R12 = DM(0x200e9038);
      F5 = F5 * F12;
      R12 = 0x3f051eb8;                 // 0.5199999809265137
      F5 = F5 * F12;
      R13 = DM(0x200e9018);
      R10 = 0x200b5000;
      R12 = 0x3cc7ae14;                 // 0.02437499910593033
      COMP(F4, F12);
      IF LE JUMP 0xbf2486;                   // -> wr_vect_else_17.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_vect_else_17.;
wr_vect_else_17.:
      R12 = 0x3d47ae14;                 // 0.04874999821186066
      COMP(F4, F12);
      IF LE JUMP 0xbf2490;                   // -> wr_vect_else_18.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_vect_else_18.;
wr_vect_else_18.:
      R12 = 0x3dc7ae14;                 // 0.09749999642372131
      COMP(F4, F12);
      IF LE JUMP 0xbf249a;                   // -> wr_vect_else_19.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_vect_else_19.;
wr_vect_else_19.:
      R12 = 0x3e47ae14;                 // 0.19499999284744263
      COMP(F4, F12);
      IF LE JUMP 0xbf24a4;                   // -> wr_vect_else_20.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_vect_else_20.;
wr_vect_else_20.:
      R12 = 0x42280000;                 // 42.0
      COMP(F13, F12);
      IF LT JUMP 0xbf24b2;                   // -> wr_vect_else_21.
      R12 = 0x42280000;                 // 42.0
      F13 = F13 - F12;
      R12 = 0x204;
      R10 = R10 + R12;
.GLOBAL wr_vect_else_21.;
wr_vect_else_21.:
      R12 = 0x42280000;                 // 42.0
      COMP(F13, F12);
      IF LT JUMP 0xbf24c4;                   // -> wr_vect_else_22.
      R12 = 0x42280000;                 // 42.0
      F13 = F13 - F12;
      R12 = 0x204;
      R10 = R10 + R12;
      R12 = 0x3f7a0be8;                 // 0.9767441749572754
      F13 = F13 * F12;
.GLOBAL wr_vect_else_22.;
wr_vect_else_22.:
      R12 = 0x3cc30c31;                 // 0.02380952425301075
      F13 = F13 * F12;
      R12 = 0x204;
      R11 = R10 + R12;
      R12 = 0x3ef5c28f;                 // 0.47999998927116394
      F6 = F12 - F4;
      R12 = 0x41649249;                 // 14.285714149475098
      F6 = F6 * F12;
      R12 = 0x0;                        // 0.0
      F6 = MAX(F6, F12);
      R12 = 0x3f800000;                 // 1.0
      F6 = MIN(F6, F12);
      F5 = F5 * F6;
      R12 = 0x3ef5c28f;                 // 0.47999998927116394
      F4 = MIN(F4, F12);
      R12 = 0x4f800000;                 // 4294967296.0
      F4 = F4 * F12;
      R9 = TRUNC F4;
      R8 = DM(16, I2);
      R14 = DM(24, I2);
      DM(24, I2) = R5;
      F15 = F5 - F14;
      R12 = 0x3d000000;                 // 0.03125
      F15 = F15 * F12;
      R0 = 0x2e5300;
      I4 = R0;
      R12 = -0x19;
      LCNTR = 32, DO vectend2 UNTIL LCE;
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
      R3 = R11 + R0;
      I1 = R3;
      R5 = DM(0, I1);
      R3 = DM(1, I1);
      F3 = F3 - F5;
      F3 = F3 * F1;
      F5 = F5 + F3;
      F5 = F5 - F2;
      F5 = F5 * F13;
      F2 = F2 + F5;
      R8 = R8 + R9;
      F14 = F14 + F15;
      F2 = F2 * F14;
      R6 = DM(0, I4);
      F2 = F2 + F6;
vectend2:
      DM(I4, M6) = F2;
      DM(16, I2) = R8;
      R4 = DM(0x200e900c);
      R12 = 0x3e2e147b;                 // 0.17000000178813934
      F4 = F4 * F12;
      R12 = DM(0x200e902c);
      F4 = F4 + F12;
      R12 = 0x3daaaaab;                 // 0.0833333358168602
      F4 = F4 * F12;
      R12 = DM(0x200e9040);
      F4 = F4 + F12;
      F15 = PASS F4;
      I12 = 0xbf2570;                        // return address - 1: wr_vect_ret_23. - 1
      JUMP 0xbf2671;                         // -> wr_vect_sub_exp2.
.GLOBAL wr_vect_ret_23.;
wr_vect_ret_23.:
      F4 = PASS F15;
      R12 = 0x3c162fc9;                 // 0.009166666306555271
      F4 = F4 * F12;
      R5 = DM(0x200e9004);
      R6 = DM(0x200e9008);
      R12 = 0x3f800000;                 // 1.0
      F5 = F5 * F6;
      R12 = DM(0x200e903c);
      F5 = F5 * F12;
      R12 = 0x3f051eb8;                 // 0.5199999809265137
      F5 = F5 * F12;
      R13 = DM(0x200e901c);
      R10 = 0x200b5000;
      R12 = 0x3cc7ae14;                 // 0.02437499910593033
      COMP(F4, F12);
      IF LE JUMP 0xbf2599;                   // -> wr_vect_else_24.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_vect_else_24.;
wr_vect_else_24.:
      R12 = 0x3d47ae14;                 // 0.04874999821186066
      COMP(F4, F12);
      IF LE JUMP 0xbf25a3;                   // -> wr_vect_else_25.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_vect_else_25.;
wr_vect_else_25.:
      R12 = 0x3dc7ae14;                 // 0.09749999642372131
      COMP(F4, F12);
      IF LE JUMP 0xbf25ad;                   // -> wr_vect_else_26.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_vect_else_26.;
wr_vect_else_26.:
      R12 = 0x3e47ae14;                 // 0.19499999284744263
      COMP(F4, F12);
      IF LE JUMP 0xbf25b7;                   // -> wr_vect_else_27.
      R12 = 0x810;
      R10 = R10 + R12;
.GLOBAL wr_vect_else_27.;
wr_vect_else_27.:
      R12 = 0x42280000;                 // 42.0
      COMP(F13, F12);
      IF LT JUMP 0xbf25c5;                   // -> wr_vect_else_28.
      R12 = 0x42280000;                 // 42.0
      F13 = F13 - F12;
      R12 = 0x204;
      R10 = R10 + R12;
.GLOBAL wr_vect_else_28.;
wr_vect_else_28.:
      R12 = 0x42280000;                 // 42.0
      COMP(F13, F12);
      IF LT JUMP 0xbf25d7;                   // -> wr_vect_else_29.
      R12 = 0x42280000;                 // 42.0
      F13 = F13 - F12;
      R12 = 0x204;
      R10 = R10 + R12;
      R12 = 0x3f7a0be8;                 // 0.9767441749572754
      F13 = F13 * F12;
.GLOBAL wr_vect_else_29.;
wr_vect_else_29.:
      R12 = 0x3cc30c31;                 // 0.02380952425301075
      F13 = F13 * F12;
      R12 = 0x204;
      R11 = R10 + R12;
      R12 = 0x3ef5c28f;                 // 0.47999998927116394
      F6 = F12 - F4;
      R12 = 0x41649249;                 // 14.285714149475098
      F6 = F6 * F12;
      R12 = 0x0;                        // 0.0
      F6 = MAX(F6, F12);
      R12 = 0x3f800000;                 // 1.0
      F6 = MIN(F6, F12);
      F5 = F5 * F6;
      R12 = 0x3ef5c28f;                 // 0.47999998927116394
      F4 = MIN(F4, F12);
      R12 = 0x4f800000;                 // 4294967296.0
      F4 = F4 * F12;
      R9 = TRUNC F4;
      R8 = DM(17, I2);
      R14 = DM(25, I2);
      DM(25, I2) = R5;
      F15 = F5 - F14;
      R12 = 0x3d000000;                 // 0.03125
      F15 = F15 * F12;
      R0 = 0x2e5300;
      I4 = R0;
      R0 = DM(0x2ddfa8);
      I3 = R0;
      R12 = -0x19;
      LCNTR = 32, DO vectend3 UNTIL LCE;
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
      R3 = R11 + R0;
      I1 = R3;
      R5 = DM(0, I1);
      R3 = DM(1, I1);
      F3 = F3 - F5;
      F3 = F3 * F1;
      F5 = F5 + F3;
      F5 = F5 - F2;
      F5 = F5 * F13;
      F2 = F2 + F5;
      R8 = R8 + R9;
      F14 = F14 + F15;
      F2 = F2 * F14;
      R6 = DM(I4, M6);
      F2 = F2 + F6;
vectend3:
      DM(I3, M6) = F2;
      DM(17, I2) = R8;
      JUMP 0xbe12bf;                    // normal output
.GLOBAL wr_vect_sub_exp2.;
wr_vect_sub_exp2.:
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
.vect..end:
      .type vect.,STT_FUNC;
