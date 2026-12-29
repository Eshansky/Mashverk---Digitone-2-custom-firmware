.SECTION/PM seg_pmco;
.GLOBAL spect.;
spect.:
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
      DM(0x2e5260) = R4;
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
      DM(0x2e5264) = R4;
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
      DM(0x2e5268) = R4;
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
      DM(0x2e526c) = R4;
      R4 = DM(8, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -8;
      R12 = 0x0;
      F4 = FLOAT R4 BY R12;
      R12 = 0x42800000;                 // 64.0
      F4 = F4 - F12;
      R12 = 0x3c800000;                 // 0.015625
      F4 = F4 * F12;
      DM(0x2e5270) = R4;
      R4 = DM(8, I3);
      R4 = LSHIFT R4 BY R11;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -8;
      R12 = 0x0;
      F4 = FLOAT R4 BY R12;
      R12 = 0x42800000;                 // 64.0
      F4 = F4 - F12;
      R12 = 0x3c800000;                 // 0.015625
      F4 = F4 * F12;
      DM(0x2e5274) = R4;
      R4 = DM(9, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -8;
      R12 = 0x0;
      F4 = FLOAT R4 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F4 = F4 * F12;
      DM(0x2e5278) = R4;
      R4 = DM(9, I3);
      R4 = LSHIFT R4 BY R11;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -8;
      R12 = 0x0;
      F4 = FLOAT R4 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F4 = F4 * F12;
      DM(0x2e527c) = R4;
      R4 = DM(10, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -8;
      R12 = 0x0;
      F4 = FLOAT R4 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F4 = F4 * F12;
      DM(0x2e5280) = R4;
      R4 = DM(10, I3);
      R4 = LSHIFT R4 BY R11;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -8;
      R12 = 0x0;
      F4 = FLOAT R4 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F4 = F4 * F12;
      DM(0x2e5284) = R4;
      R4 = DM(11, I3);
      R4 = LSHIFT R4 BY R11;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -8;
      R12 = 0x0;
      F4 = FLOAT R4 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F4 = F4 * F12;
      DM(0x2e5288) = R4;
      R4 = DM(12, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -8;
      R12 = 0x0;
      F4 = FLOAT R4 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F4 = F4 * F12;
      DM(0x2e528c) = R4;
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
      DM(0x2e5290) = R4;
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
      DM(0x2e5294) = R4;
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
      DM(0x2e5298) = R4;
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
      DM(0x2e529c) = R4;
      R4 = DM(0, I3);
      R4 = LSHIFT R4 BY R11;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R12 = -0x8;
      F4 = FLOAT R4 BY R12;
      R12 = 0x42800000;                 // 64.0
      F4 = F4 - F12;
      R12 = 0x0;                        // 0.0
      COMP(F4, F12);
      IF LE JUMP 0xbf31c4;                   // -> wr_spect_else_1.
      R12 = 0x3f820821;                 // 1.0158730745315552
      F4 = F4 * F12;
.GLOBAL wr_spect_else_1.;
wr_spect_else_1.:
      R12 = 0x3c000000;                 // 0.0078125
      F4 = F4 * F12;
      DM(0x2e52a4) = R4;
      R4 = DM(20, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R12 = -0x8;
      F4 = FLOAT R4 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F4 = F4 * F12;
      R12 = 0x3f800000;                 // 1.0
      F4 = F12 - F4;
      DM(0x2e52a8) = R4;
      R0 = DM(0x2dde9c);
      I2 = R0;
      R0 = DM(0, I2);                   // on
      R12 = 0x480;
      COMP(R0, R12);
      IF EQ JUMP 0xbf3215;                   // -> wr_spect_else_2.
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
.GLOBAL wr_spect_else_2.;
wr_spect_else_2.:
      R4 = DM(0x2ddfd0);
      R12 = DM(0x2e5260);
      F4 = F4 + F12;
      R12 = 0x428a0000;                 // 69.0
      F4 = F4 - F12;
      R12 = 0x3daaaaab;                 // 0.0833333358168602
      F4 = F4 * F12;
      DM(0x2e52a0) = R4;
      F15 = PASS F4;
      I12 = 0xbf322e;                        // return address - 1: wr_spect_ret_3. - 1
      JUMP 0xbf3938;                         // -> wr_spect_sub_exp2.
.GLOBAL wr_spect_ret_3.;
wr_spect_ret_3.:
      F4 = PASS F15;
      R12 = 0x3c162fc9;                 // 0.009166666306555271
      F4 = F4 * F12;
      DM(0x2e52a0) = R4;
      R4 = DM(0x2e5264);
      R12 = 0x40e00000;                 // 7.0
      F4 = F4 * F12;
      DM(0x2e5264) = R4;
      R4 = DM(0x2e5268);
      R12 = 0x3f800000;                 // 1.0
      F4 = F12 - F4;
      F4 = F4 * F4;
      R12 = 0x3fb33333;                 // 1.399999976158142
      F4 = F4 * F12;
      R12 = 0x3df5c28f;                 // 0.11999999731779099
      F4 = F4 + F12;
      DM(0x2e5268) = R4;
      R4 = DM(0x2e5278);
      R12 = 0x0;                        // 0.0
      F4 = F4 * F12;
      R12 = 0x3f800000;                 // 1.0
      F4 = F4 + F12;
      F4 = F4 * F12;
      R12 = DM(0x2e52a0);
      F4 = F4 * F12;
      R5 = DM(0x2e5264);
      R12 = 0x0;                        // 0.0
      F5 = F5 - F12;
      F5 = ABS F5;
      R12 = DM(0x2e5268);
      F5 = F5 * F12;
      R12 = 0x3f800000;                 // 1.0
      F5 = MIN(F5, F12);
      R12 = DM(0x2e526c);
      F5 = F5 * F12;
      R12 = 0x3f800000;                 // 1.0
      F5 = F12 - F5;
      R12 = DM(0x2e5280);
      F5 = F5 * F12;
      R12 = DM(0x2e527c);
      F5 = F5 * F12;
      R6 = DM(0x2e5270);
      R12 = 0x3f800000;                 // 1.0
      F6 = F6 * F12;
      R12 = 0x0;                        // 0.0
      F6 = MIN(F6, F12);
      R12 = 0x3f800000;                 // 1.0
      F6 = F6 + F12;
      F5 = F5 * F6;
      R6 = DM(0x2e5274);
      R12 = -0x40a00000;                // -0.875
      F6 = F6 * F12;
      R12 = 0x3f800000;                 // 1.0
      F6 = F6 + F12;
      F5 = F5 * F6;
      R12 = 0x3eb851ec;                 // 0.36000001430511475
      F5 = F5 * F12;
      R10 = 0x2e4b00;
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
      R12 = -0x18;
      LCNTR = 32, DO spectend0_sin256 UNTIL LCE;
      R0 = LSHIFT R8 BY -24;
      R0 = LSHIFT R0 BY 2;
      R3 = R10 + R0;
      F14 = F14 + F15, I1 = R3;
      R1 = FEXT R8 BY 0:24;
      F1 = FLOAT R1 BY R12, R2 = DM(0, I1);
      R8 = R8 + R9, R3 = DM(1, I1);
      F3 = F3 - F2;
      F3 = F3 * F1;
      F2 = F2 + F3;
      F2 = F2 * F14;
spectend0_sin256:
      DM(I4, M6) = F2;
.GLOBAL wr_spect_done_5.;
wr_spect_done_5.:
      DM(14, I2) = R8;
      R4 = DM(0x2e5278);
      R12 = 0x3c03126f;                 // 0.00800000037997961
      F4 = F4 * F12;
      R12 = 0x3f800000;                 // 1.0
      F4 = F4 + F12;
      R12 = 0x40000000;                 // 2.0
      F4 = F4 * F12;
      R12 = DM(0x2e52a4);
      F4 = F4 + F12;
      R12 = DM(0x2e52a0);
      F4 = F4 * F12;
      R5 = DM(0x2e5264);
      R12 = 0x3f800000;                 // 1.0
      F5 = F5 - F12;
      F5 = ABS F5;
      R12 = DM(0x2e5268);
      F5 = F5 * F12;
      R12 = 0x3f800000;                 // 1.0
      F5 = MIN(F5, F12);
      R12 = DM(0x2e526c);
      F5 = F5 * F12;
      R12 = 0x3f800000;                 // 1.0
      F5 = F12 - F5;
      R12 = DM(0x2e5284);
      F5 = F5 * F12;
      R12 = DM(0x2e527c);
      F5 = F5 * F12;
      R6 = DM(0x2e5270);
      R12 = -0x40800000;                // -1.0
      F6 = F6 * F12;
      R12 = 0x0;                        // 0.0
      F6 = MIN(F6, F12);
      R12 = 0x3f800000;                 // 1.0
      F6 = F6 + F12;
      F5 = F5 * F6;
      R6 = DM(0x2e5274);
      R12 = -0x40e00000;                // -0.625
      F6 = F6 * F12;
      R12 = 0x3f800000;                 // 1.0
      F6 = F6 + F12;
      F5 = F5 * F6;
      R12 = 0x3eb851ec;                 // 0.36000001430511475
      F5 = F5 * F12;
      R10 = 0x2e4b00;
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
      R0 = R14 OR R5;
      IF NE JUMP 0xbf33b1;                   // -> wr_spect_active_8.
      R0 = 0x2e5300;
      I1 = R0;
      R1 = 0x0;
      R0 = 0x0;
      LCNTR = 8, DO spectcheck1 UNTIL LCE;
      R1 = MIN(R1, R0), R0 = DM(I1, M6);
      R1 = MIN(R1, R0), R0 = DM(I1, M6);
      R1 = MIN(R1, R0), R0 = DM(I1, M6);
spectcheck1:
      R1 = MIN(R1, R0), R0 = DM(I1, M6);
      R1 = MIN(R1, R0);
      R0 = -0x80000000;
      COMP(R1, R0);
      IF NE JUMP 0xbf33e5;                   // -> wr_spect_zero_6.
.GLOBAL wr_spect_active_8.;
wr_spect_active_8.:
      R0 = 0x2e5300;
      I4 = R0;
      R12 = -0x18;
      LCNTR = 32, DO spectend1_sin256 UNTIL LCE;
      R0 = LSHIFT R8 BY -24;
      R0 = LSHIFT R0 BY 2;
      R3 = R10 + R0;
      F14 = F14 + F15, I1 = R3;
      R1 = FEXT R8 BY 0:24;
      F1 = FLOAT R1 BY R12, R2 = DM(0, I1);
      R8 = R8 + R9, R3 = DM(1, I1);
      F3 = F3 - F2;
      F3 = F3 * F1;
      F2 = F2 + F3;
      F2 = F2 * F14, R6 = DM(0, I4);
      F2 = F2 + F6;
spectend1_sin256:
      DM(I4, M6) = F2;
      JUMP 0xbf33e9;                         // -> wr_spect_done_7.
.GLOBAL wr_spect_zero_6.;
wr_spect_zero_6.:
      R0 = LSHIFT R9 BY 5;
      R8 = R8 + R0;
.GLOBAL wr_spect_done_7.;
wr_spect_done_7.:
      DM(15, I2) = R8;
      R4 = DM(0x2e5278);
      R12 = 0x3d03126f;                 // 0.03200000151991844
      F4 = F4 * F12;
      R12 = 0x3f800000;                 // 1.0
      F4 = F4 + F12;
      R12 = 0x40400000;                 // 3.0
      F4 = F4 * F12;
      R12 = DM(0x2e52a4);
      F4 = F4 + F12;
      R12 = DM(0x2e52a0);
      F4 = F4 * F12;
      R5 = DM(0x2e5264);
      R12 = 0x40000000;                 // 2.0
      F5 = F5 - F12;
      F5 = ABS F5;
      R12 = DM(0x2e5268);
      F5 = F5 * F12;
      R12 = 0x3f800000;                 // 1.0
      F5 = MIN(F5, F12);
      R12 = DM(0x2e526c);
      F5 = F5 * F12;
      R12 = 0x3f800000;                 // 1.0
      F5 = F12 - F5;
      R12 = DM(0x2e5288);
      F5 = F5 * F12;
      R12 = DM(0x2e527c);
      F5 = F5 * F12;
      R6 = DM(0x2e5270);
      R12 = 0x3f800000;                 // 1.0
      F6 = F6 * F12;
      R12 = 0x0;                        // 0.0
      F6 = MIN(F6, F12);
      R12 = 0x3f800000;                 // 1.0
      F6 = F6 + F12;
      F5 = F5 * F6;
      R6 = DM(0x2e5274);
      R12 = -0x41400000;                // -0.375
      F6 = F6 * F12;
      R12 = 0x3f800000;                 // 1.0
      F6 = F6 + F12;
      F5 = F5 * F6;
      R12 = 0x3eb851ec;                 // 0.36000001430511475
      F5 = F5 * F12;
      R12 = DM(0x2e52a8);
      F5 = F5 * F12;
      R10 = 0x2e4b00;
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
      R0 = R14 OR R5;
      IF NE JUMP 0xbf349c;                   // -> wr_spect_active_11.
      R0 = 0x2e5300;
      I1 = R0;
      R1 = 0x0;
      R0 = 0x0;
      LCNTR = 8, DO spectcheck2 UNTIL LCE;
      R1 = MIN(R1, R0), R0 = DM(I1, M6);
      R1 = MIN(R1, R0), R0 = DM(I1, M6);
      R1 = MIN(R1, R0), R0 = DM(I1, M6);
spectcheck2:
      R1 = MIN(R1, R0), R0 = DM(I1, M6);
      R1 = MIN(R1, R0);
      R0 = -0x80000000;
      COMP(R1, R0);
      IF NE JUMP 0xbf34d0;                   // -> wr_spect_zero_9.
.GLOBAL wr_spect_active_11.;
wr_spect_active_11.:
      R0 = 0x2e5300;
      I4 = R0;
      R12 = -0x18;
      LCNTR = 32, DO spectend2_sin256 UNTIL LCE;
      R0 = LSHIFT R8 BY -24;
      R0 = LSHIFT R0 BY 2;
      R3 = R10 + R0;
      F14 = F14 + F15, I1 = R3;
      R1 = FEXT R8 BY 0:24;
      F1 = FLOAT R1 BY R12, R2 = DM(0, I1);
      R8 = R8 + R9, R3 = DM(1, I1);
      F3 = F3 - F2;
      F3 = F3 * F1;
      F2 = F2 + F3;
      F2 = F2 * F14, R6 = DM(0, I4);
      F2 = F2 + F6;
spectend2_sin256:
      DM(I4, M6) = F2;
      JUMP 0xbf34d4;                         // -> wr_spect_done_10.
.GLOBAL wr_spect_zero_9.;
wr_spect_zero_9.:
      R0 = LSHIFT R9 BY 5;
      R8 = R8 + R0;
.GLOBAL wr_spect_done_10.;
wr_spect_done_10.:
      DM(16, I2) = R8;
      R4 = DM(0x2e5278);
      R12 = 0x3d9374bc;                 // 0.07199999690055847
      F4 = F4 * F12;
      R12 = 0x3f800000;                 // 1.0
      F4 = F4 + F12;
      R12 = 0x40800000;                 // 4.0
      F4 = F4 * F12;
      R12 = DM(0x2e52a4);
      F4 = F4 + F12;
      R12 = DM(0x2e52a0);
      F4 = F4 * F12;
      R5 = DM(0x2e5264);
      R12 = 0x40400000;                 // 3.0
      F5 = F5 - F12;
      F5 = ABS F5;
      R12 = DM(0x2e5268);
      F5 = F5 * F12;
      R12 = 0x3f800000;                 // 1.0
      F5 = MIN(F5, F12);
      R12 = DM(0x2e526c);
      F5 = F5 * F12;
      R12 = 0x3f800000;                 // 1.0
      F5 = F12 - F5;
      R12 = DM(0x2e528c);
      F5 = F5 * F12;
      R12 = DM(0x2e527c);
      F5 = F5 * F12;
      R6 = DM(0x2e5270);
      R12 = -0x40800000;                // -1.0
      F6 = F6 * F12;
      R12 = 0x0;                        // 0.0
      F6 = MIN(F6, F12);
      R12 = 0x3f800000;                 // 1.0
      F6 = F6 + F12;
      F5 = F5 * F6;
      R6 = DM(0x2e5274);
      R12 = -0x42000000;                // -0.125
      F6 = F6 * F12;
      R12 = 0x3f800000;                 // 1.0
      F6 = F6 + F12;
      F5 = F5 * F6;
      R12 = 0x3eb851ec;                 // 0.36000001430511475
      F5 = F5 * F12;
      R10 = 0x2e4b00;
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
      R0 = R14 OR R5;
      IF NE JUMP 0xbf3583;                   // -> wr_spect_active_14.
      R0 = 0x2e5300;
      I1 = R0;
      R1 = 0x0;
      R0 = 0x0;
      LCNTR = 8, DO spectcheck3 UNTIL LCE;
      R1 = MIN(R1, R0), R0 = DM(I1, M6);
      R1 = MIN(R1, R0), R0 = DM(I1, M6);
      R1 = MIN(R1, R0), R0 = DM(I1, M6);
spectcheck3:
      R1 = MIN(R1, R0), R0 = DM(I1, M6);
      R1 = MIN(R1, R0);
      R0 = -0x80000000;
      COMP(R1, R0);
      IF NE JUMP 0xbf35b7;                   // -> wr_spect_zero_12.
.GLOBAL wr_spect_active_14.;
wr_spect_active_14.:
      R0 = 0x2e5300;
      I4 = R0;
      R12 = -0x18;
      LCNTR = 32, DO spectend3_sin256 UNTIL LCE;
      R0 = LSHIFT R8 BY -24;
      R0 = LSHIFT R0 BY 2;
      R3 = R10 + R0;
      F14 = F14 + F15, I1 = R3;
      R1 = FEXT R8 BY 0:24;
      F1 = FLOAT R1 BY R12, R2 = DM(0, I1);
      R8 = R8 + R9, R3 = DM(1, I1);
      F3 = F3 - F2;
      F3 = F3 * F1;
      F2 = F2 + F3;
      F2 = F2 * F14, R6 = DM(0, I4);
      F2 = F2 + F6;
spectend3_sin256:
      DM(I4, M6) = F2;
      JUMP 0xbf35bb;                         // -> wr_spect_done_13.
.GLOBAL wr_spect_zero_12.;
wr_spect_zero_12.:
      R0 = LSHIFT R9 BY 5;
      R8 = R8 + R0;
.GLOBAL wr_spect_done_13.;
wr_spect_done_13.:
      DM(17, I2) = R8;
      R4 = DM(0x2e5278);
      R12 = 0x3e03126f;                 // 0.12800000607967377
      F4 = F4 * F12;
      R12 = 0x3f800000;                 // 1.0
      F4 = F4 + F12;
      R12 = 0x40a00000;                 // 5.0
      F4 = F4 * F12;
      R12 = DM(0x2e52a4);
      F4 = F4 + F12;
      R12 = DM(0x2e52a0);
      F4 = F4 * F12;
      R5 = DM(0x2e5264);
      R12 = 0x40800000;                 // 4.0
      F5 = F5 - F12;
      F5 = ABS F5;
      R12 = DM(0x2e5268);
      F5 = F5 * F12;
      R12 = 0x3f800000;                 // 1.0
      F5 = MIN(F5, F12);
      R12 = DM(0x2e526c);
      F5 = F5 * F12;
      R12 = 0x3f800000;                 // 1.0
      F5 = F12 - F5;
      R12 = DM(0x2e5290);
      F5 = F5 * F12;
      R12 = DM(0x2e527c);
      F5 = F5 * F12;
      R6 = DM(0x2e5270);
      R12 = 0x3f800000;                 // 1.0
      F6 = F6 * F12;
      R12 = 0x0;                        // 0.0
      F6 = MIN(F6, F12);
      R12 = 0x3f800000;                 // 1.0
      F6 = F6 + F12;
      F5 = F5 * F6;
      R6 = DM(0x2e5274);
      R12 = 0x3e000000;                 // 0.125
      F6 = F6 * F12;
      R12 = 0x3f800000;                 // 1.0
      F6 = F6 + F12;
      F5 = F5 * F6;
      R12 = 0x3eb851ec;                 // 0.36000001430511475
      F5 = F5 * F12;
      R10 = 0x2e4b00;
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
      R8 = DM(18, I2);
      R14 = DM(26, I2);
      DM(26, I2) = R5;
      F15 = F5 - F14;
      R12 = 0x3d000000;                 // 0.03125
      F15 = F15 * F12;
      R0 = R14 OR R5;
      IF NE JUMP 0xbf366a;                   // -> wr_spect_active_17.
      R0 = 0x2e5300;
      I1 = R0;
      R1 = 0x0;
      R0 = 0x0;
      LCNTR = 8, DO spectcheck4 UNTIL LCE;
      R1 = MIN(R1, R0), R0 = DM(I1, M6);
      R1 = MIN(R1, R0), R0 = DM(I1, M6);
      R1 = MIN(R1, R0), R0 = DM(I1, M6);
spectcheck4:
      R1 = MIN(R1, R0), R0 = DM(I1, M6);
      R1 = MIN(R1, R0);
      R0 = -0x80000000;
      COMP(R1, R0);
      IF NE JUMP 0xbf369e;                   // -> wr_spect_zero_15.
.GLOBAL wr_spect_active_17.;
wr_spect_active_17.:
      R0 = 0x2e5300;
      I4 = R0;
      R12 = -0x18;
      LCNTR = 32, DO spectend4_sin256 UNTIL LCE;
      R0 = LSHIFT R8 BY -24;
      R0 = LSHIFT R0 BY 2;
      R3 = R10 + R0;
      F14 = F14 + F15, I1 = R3;
      R1 = FEXT R8 BY 0:24;
      F1 = FLOAT R1 BY R12, R2 = DM(0, I1);
      R8 = R8 + R9, R3 = DM(1, I1);
      F3 = F3 - F2;
      F3 = F3 * F1;
      F2 = F2 + F3;
      F2 = F2 * F14, R6 = DM(0, I4);
      F2 = F2 + F6;
spectend4_sin256:
      DM(I4, M6) = F2;
      JUMP 0xbf36a2;                         // -> wr_spect_done_16.
.GLOBAL wr_spect_zero_15.;
wr_spect_zero_15.:
      R0 = LSHIFT R9 BY 5;
      R8 = R8 + R0;
.GLOBAL wr_spect_done_16.;
wr_spect_done_16.:
      DM(18, I2) = R8;
      R4 = DM(0x2e5278);
      R12 = 0x3e4ccccd;                 // 0.20000000298023224
      F4 = F4 * F12;
      R12 = 0x3f800000;                 // 1.0
      F4 = F4 + F12;
      R12 = 0x40c00000;                 // 6.0
      F4 = F4 * F12;
      R12 = DM(0x2e52a4);
      F4 = F4 + F12;
      R12 = DM(0x2e52a0);
      F4 = F4 * F12;
      R5 = DM(0x2e5264);
      R12 = 0x40a00000;                 // 5.0
      F5 = F5 - F12;
      F5 = ABS F5;
      R12 = DM(0x2e5268);
      F5 = F5 * F12;
      R12 = 0x3f800000;                 // 1.0
      F5 = MIN(F5, F12);
      R12 = DM(0x2e526c);
      F5 = F5 * F12;
      R12 = 0x3f800000;                 // 1.0
      F5 = F12 - F5;
      R12 = DM(0x2e5294);
      F5 = F5 * F12;
      R12 = DM(0x2e527c);
      F5 = F5 * F12;
      R6 = DM(0x2e5270);
      R12 = -0x40800000;                // -1.0
      F6 = F6 * F12;
      R12 = 0x0;                        // 0.0
      F6 = MIN(F6, F12);
      R12 = 0x3f800000;                 // 1.0
      F6 = F6 + F12;
      F5 = F5 * F6;
      R6 = DM(0x2e5274);
      R12 = 0x3ec00000;                 // 0.375
      F6 = F6 * F12;
      R12 = 0x3f800000;                 // 1.0
      F6 = F6 + F12;
      F5 = F5 * F6;
      R12 = 0x3eb851ec;                 // 0.36000001430511475
      F5 = F5 * F12;
      R12 = DM(0x2e52a8);
      F5 = F5 * F12;
      R10 = 0x2e4b00;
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
      R8 = DM(19, I2);
      R14 = DM(27, I2);
      DM(27, I2) = R5;
      F15 = F5 - F14;
      R12 = 0x3d000000;                 // 0.03125
      F15 = F15 * F12;
      R0 = R14 OR R5;
      IF NE JUMP 0xbf3755;                   // -> wr_spect_active_20.
      R0 = 0x2e5300;
      I1 = R0;
      R1 = 0x0;
      R0 = 0x0;
      LCNTR = 8, DO spectcheck5 UNTIL LCE;
      R1 = MIN(R1, R0), R0 = DM(I1, M6);
      R1 = MIN(R1, R0), R0 = DM(I1, M6);
      R1 = MIN(R1, R0), R0 = DM(I1, M6);
spectcheck5:
      R1 = MIN(R1, R0), R0 = DM(I1, M6);
      R1 = MIN(R1, R0);
      R0 = -0x80000000;
      COMP(R1, R0);
      IF NE JUMP 0xbf3789;                   // -> wr_spect_zero_18.
.GLOBAL wr_spect_active_20.;
wr_spect_active_20.:
      R0 = 0x2e5300;
      I4 = R0;
      R12 = -0x18;
      LCNTR = 32, DO spectend5_sin256 UNTIL LCE;
      R0 = LSHIFT R8 BY -24;
      R0 = LSHIFT R0 BY 2;
      R3 = R10 + R0;
      F14 = F14 + F15, I1 = R3;
      R1 = FEXT R8 BY 0:24;
      F1 = FLOAT R1 BY R12, R2 = DM(0, I1);
      R8 = R8 + R9, R3 = DM(1, I1);
      F3 = F3 - F2;
      F3 = F3 * F1;
      F2 = F2 + F3;
      F2 = F2 * F14, R6 = DM(0, I4);
      F2 = F2 + F6;
spectend5_sin256:
      DM(I4, M6) = F2;
      JUMP 0xbf378d;                         // -> wr_spect_done_19.
.GLOBAL wr_spect_zero_18.;
wr_spect_zero_18.:
      R0 = LSHIFT R9 BY 5;
      R8 = R8 + R0;
.GLOBAL wr_spect_done_19.;
wr_spect_done_19.:
      DM(19, I2) = R8;
      R4 = DM(0x2e5278);
      R12 = 0x3e9374bc;                 // 0.2879999876022339
      F4 = F4 * F12;
      R12 = 0x3f800000;                 // 1.0
      F4 = F4 + F12;
      R12 = 0x40e00000;                 // 7.0
      F4 = F4 * F12;
      R12 = DM(0x2e52a4);
      F4 = F4 + F12;
      R12 = DM(0x2e52a0);
      F4 = F4 * F12;
      R5 = DM(0x2e5264);
      R12 = 0x40c00000;                 // 6.0
      F5 = F5 - F12;
      F5 = ABS F5;
      R12 = DM(0x2e5268);
      F5 = F5 * F12;
      R12 = 0x3f800000;                 // 1.0
      F5 = MIN(F5, F12);
      R12 = DM(0x2e526c);
      F5 = F5 * F12;
      R12 = 0x3f800000;                 // 1.0
      F5 = F12 - F5;
      R12 = DM(0x2e5298);
      F5 = F5 * F12;
      R12 = DM(0x2e527c);
      F5 = F5 * F12;
      R6 = DM(0x2e5270);
      R12 = 0x3f800000;                 // 1.0
      F6 = F6 * F12;
      R12 = 0x0;                        // 0.0
      F6 = MIN(F6, F12);
      R12 = 0x3f800000;                 // 1.0
      F6 = F6 + F12;
      F5 = F5 * F6;
      R6 = DM(0x2e5274);
      R12 = 0x3f200000;                 // 0.625
      F6 = F6 * F12;
      R12 = 0x3f800000;                 // 1.0
      F6 = F6 + F12;
      F5 = F5 * F6;
      R12 = 0x3eb851ec;                 // 0.36000001430511475
      F5 = F5 * F12;
      R10 = 0x2e4b00;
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
      R8 = DM(20, I2);
      R14 = DM(28, I2);
      DM(28, I2) = R5;
      F15 = F5 - F14;
      R12 = 0x3d000000;                 // 0.03125
      F15 = F15 * F12;
      R0 = R14 OR R5;
      IF NE JUMP 0xbf383c;                   // -> wr_spect_active_23.
      R0 = 0x2e5300;
      I1 = R0;
      R1 = 0x0;
      R0 = 0x0;
      LCNTR = 8, DO spectcheck6 UNTIL LCE;
      R1 = MIN(R1, R0), R0 = DM(I1, M6);
      R1 = MIN(R1, R0), R0 = DM(I1, M6);
      R1 = MIN(R1, R0), R0 = DM(I1, M6);
spectcheck6:
      R1 = MIN(R1, R0), R0 = DM(I1, M6);
      R1 = MIN(R1, R0);
      R0 = -0x80000000;
      COMP(R1, R0);
      IF NE JUMP 0xbf3870;                   // -> wr_spect_zero_21.
.GLOBAL wr_spect_active_23.;
wr_spect_active_23.:
      R0 = 0x2e5300;
      I4 = R0;
      R12 = -0x18;
      LCNTR = 32, DO spectend6_sin256 UNTIL LCE;
      R0 = LSHIFT R8 BY -24;
      R0 = LSHIFT R0 BY 2;
      R3 = R10 + R0;
      F14 = F14 + F15, I1 = R3;
      R1 = FEXT R8 BY 0:24;
      F1 = FLOAT R1 BY R12, R2 = DM(0, I1);
      R8 = R8 + R9, R3 = DM(1, I1);
      F3 = F3 - F2;
      F3 = F3 * F1;
      F2 = F2 + F3;
      F2 = F2 * F14, R6 = DM(0, I4);
      F2 = F2 + F6;
spectend6_sin256:
      DM(I4, M6) = F2;
      JUMP 0xbf3874;                         // -> wr_spect_done_22.
.GLOBAL wr_spect_zero_21.;
wr_spect_zero_21.:
      R0 = LSHIFT R9 BY 5;
      R8 = R8 + R0;
.GLOBAL wr_spect_done_22.;
wr_spect_done_22.:
      DM(20, I2) = R8;
      R4 = DM(0x2e5278);
      R12 = 0x3ec8b439;                 // 0.3919999897480011
      F4 = F4 * F12;
      R12 = 0x3f800000;                 // 1.0
      F4 = F4 + F12;
      R12 = 0x41000000;                 // 8.0
      F4 = F4 * F12;
      R12 = DM(0x2e52a4);
      F4 = F4 + F12;
      R12 = DM(0x2e52a0);
      F4 = F4 * F12;
      R5 = DM(0x2e5264);
      R12 = 0x40e00000;                 // 7.0
      F5 = F5 - F12;
      F5 = ABS F5;
      R12 = DM(0x2e5268);
      F5 = F5 * F12;
      R12 = 0x3f800000;                 // 1.0
      F5 = MIN(F5, F12);
      R12 = DM(0x2e526c);
      F5 = F5 * F12;
      R12 = 0x3f800000;                 // 1.0
      F5 = F12 - F5;
      R12 = DM(0x2e529c);
      F5 = F5 * F12;
      R12 = DM(0x2e527c);
      F5 = F5 * F12;
      R6 = DM(0x2e5270);
      R12 = -0x40800000;                // -1.0
      F6 = F6 * F12;
      R12 = 0x0;                        // 0.0
      F6 = MIN(F6, F12);
      R12 = 0x3f800000;                 // 1.0
      F6 = F6 + F12;
      F5 = F5 * F6;
      R6 = DM(0x2e5274);
      R12 = 0x3f600000;                 // 0.875
      F6 = F6 * F12;
      R12 = 0x3f800000;                 // 1.0
      F6 = F6 + F12;
      F5 = F5 * F6;
      R12 = 0x3eb851ec;                 // 0.36000001430511475
      F5 = F5 * F12;
      R10 = 0x2e4b00;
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
      R8 = DM(21, I2);
      R14 = DM(29, I2);
      DM(29, I2) = R5;
      F15 = F5 - F14;
      R12 = 0x3d000000;                 // 0.03125
      F15 = F15 * F12;
      R0 = 0x2e5300;
      I4 = R0;
      R0 = DM(0x2ddfa8);
      I3 = R0;
      R12 = -0x18;
      LCNTR = 32, DO spectend7_sin256 UNTIL LCE;
      R0 = LSHIFT R8 BY -24;
      R0 = LSHIFT R0 BY 2;
      R3 = R10 + R0;
      F14 = F14 + F15, I1 = R3;
      R1 = FEXT R8 BY 0:24;
      F1 = FLOAT R1 BY R12, R2 = DM(0, I1);
      R8 = R8 + R9, R3 = DM(1, I1);
      F3 = F3 - F2;
      F3 = F3 * F1;
      F2 = F2 + F3;
      F2 = F2 * F14, R6 = DM(I4, M6);
      F2 = F2 + F6;
spectend7_sin256:
      DM(I3, M6) = F2;
.GLOBAL wr_spect_done_25.;
wr_spect_done_25.:
      DM(21, I2) = R8;
      JUMP 0xbe12bf;                    // normal output
.GLOBAL wr_spect_sub_exp2.;
wr_spect_sub_exp2.:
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
.spect..end:
      .type spect.,STT_FUNC;
