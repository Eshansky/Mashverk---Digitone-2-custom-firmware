.SECTION/PM seg_pmco;
.GLOBAL disperse.;
disperse.:
      R0 = DM(22, I2);
      DM(0x2e5260) = R0;
      R0 = DM(23, I2);
      DM(0x2e5264) = R0;
      R0 = DM(24, I2);
      DM(0x2e5268) = R0;
      R0 = DM(25, I2);
      DM(0x2e526c) = R0;
      R0 = DM(26, I2);
      DM(0x2e5270) = R0;
      R0 = DM(27, I2);
      DM(0x2e5274) = R0;
      R0 = DM(28, I2);
      DM(0x2e5278) = R0;
      R0 = DM(31, I2);
      DM(0x2e5284) = R0;
      R0 = DM(32, I2);
      DM(0x2e5288) = R0;
      R0 = DM(33, I2);
      DM(0x2e528c) = R0;
      R0 = DM(34, I2);
      DM(0x2e5290) = R0;
      R0 = DM(35, I2);
      DM(0x2e5294) = R0;
      R0 = DM(36, I2);
      DM(0x2e5298) = R0;
      R0 = DM(37, I2);
      DM(0x2e529c) = R0;
      R0 = DM(38, I2);
      DM(0x2e52a0) = R0;
      R0 = DM(39, I2);
      DM(0x2e52a4) = R0;
      R0 = DM(11, I2);
      R12 = 0x7f;
      R0 = R0 AND R12;
      R0 = LSHIFT R0 BY 3;
      R12 = 0x200aa000;
      R0 = R12 + R0;
      I1 = R0;
      R0 = DM(0, I1);
      DM(0x2e52d0) = R0;
      R0 = DM(1, I1);
      DM(0x2e52d4) = R0;
      R0 = DM(12, I2);
      R12 = 0x7f;
      R0 = R0 AND R12;
      R0 = LSHIFT R0 BY 3;
      R12 = 0x200aa400;
      R0 = R12 + R0;
      I1 = R0;
      R0 = DM(0, I1);
      DM(0x2e52d8) = R0;
      R0 = DM(1, I1);
      DM(0x2e52dc) = R0;
      R4 = DM(13, I2);
      R12 = 0x0;
      F4 = FLOAT R4 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F4 = F4 * F12;
      R12 = 0x40800000;                 // 4.0
      F4 = F4 * F12;
      F0 = PASS F4;
      R12 = 0x0;                        // 0.0
      F0 = MAX(F0, F12);
      R12 = 0x3f800000;                 // 1.0
      F0 = MIN(F0, F12);
      DM(0x2e52a8) = R0;
      F0 = PASS F4;
      R12 = 0x3f800000;                 // 1.0
      F0 = F0 - F12;
      R12 = 0x0;                        // 0.0
      F0 = MAX(F0, F12);
      R12 = 0x3f800000;                 // 1.0
      F0 = MIN(F0, F12);
      DM(0x2e52ac) = R0;
      F0 = PASS F4;
      R12 = 0x40000000;                 // 2.0
      F0 = F0 - F12;
      R12 = 0x0;                        // 0.0
      F0 = MAX(F0, F12);
      R12 = 0x3f800000;                 // 1.0
      F0 = MIN(F0, F12);
      DM(0x2e52b0) = R0;
      F0 = PASS F4;
      R12 = 0x40400000;                 // 3.0
      F0 = F0 - F12;
      R12 = 0x0;                        // 0.0
      F0 = MAX(F0, F12);
      R12 = 0x3f800000;                 // 1.0
      F0 = MIN(F0, F12);
      DM(0x2e52b4) = R0;
      R0 = DM(15, I2);
      R12 = 0x7f;
      R0 = R0 AND R12;
      R0 = LSHIFT R0 BY 3;
      R12 = 0x200aa000;
      R0 = R12 + R0;
      I1 = R0;
      R0 = DM(0, I1);
      DM(0x2e52e0) = R0;
      R0 = DM(1, I1);
      DM(0x2e52e4) = R0;
      R0 = DM(16, I2);
      R12 = 0x7f;
      R0 = R0 AND R12;
      R0 = LSHIFT R0 BY 3;
      R12 = 0x200aa400;
      R0 = R12 + R0;
      I1 = R0;
      R0 = DM(0, I1);
      DM(0x2e52e8) = R0;
      R0 = DM(1, I1);
      DM(0x2e52ec) = R0;
      R4 = DM(17, I2);
      R12 = 0x0;
      F4 = FLOAT R4 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F4 = F4 * F12;
      R12 = 0x40800000;                 // 4.0
      F4 = F4 * F12;
      F0 = PASS F4;
      R12 = 0x0;                        // 0.0
      F0 = MAX(F0, F12);
      R12 = 0x3f800000;                 // 1.0
      F0 = MIN(F0, F12);
      DM(0x2e52b8) = R0;
      F0 = PASS F4;
      R12 = 0x3f800000;                 // 1.0
      F0 = F0 - F12;
      R12 = 0x0;                        // 0.0
      F0 = MAX(F0, F12);
      R12 = 0x3f800000;                 // 1.0
      F0 = MIN(F0, F12);
      DM(0x2e52bc) = R0;
      F0 = PASS F4;
      R12 = 0x40000000;                 // 2.0
      F0 = F0 - F12;
      R12 = 0x0;                        // 0.0
      F0 = MAX(F0, F12);
      R12 = 0x3f800000;                 // 1.0
      F0 = MIN(F0, F12);
      DM(0x2e52c0) = R0;
      F0 = PASS F4;
      R12 = 0x40400000;                 // 3.0
      F0 = F0 - F12;
      R12 = 0x0;                        // 0.0
      F0 = MAX(F0, F12);
      R12 = 0x3f800000;                 // 1.0
      F0 = MIN(F0, F12);
      DM(0x2e52c4) = R0;
      R4 = DM(14, I2);
      R12 = 0x0;
      F4 = FLOAT R4 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F4 = F4 * F12;
      DM(0x2e52c8) = R4;
      R0 = 0x2e52a8;
      I1 = R0;
      R14 = DM(19, I2);
      R15 = DM(21, I2);
      LCNTR = 32, DO dlast UNTIL LCE;
      R0 = DM(I4, M6);
      F13 = PASS F0, R1 = DM(-17, I1);
      R6 = DM(10, I1);
      R7 = DM(11, I1);
      R4 = DM(12, I1);
      R5 = DM(13, I1);
      F8 = F0 * F4, R2 = DM(-18, I1);
      F12 = F1 * F5;
      F10 = F0 * F5, F8 = F8 + F12;
      F12 = F1 * F4;
      F12 = F2 * F7, F3 = F10 - F12;
      F11 = F3 * F6;
      F10 = F3 * F7, F1 = F11 + F12;
      F12 = F2 * F6, DM(-17, I1) = R1;
      F8 = F8 - F0, R3 = DM(0, I1);
      F8 = F8 * F3, R1 = DM(-15, I1);
      F2 = F10 - F12;
      F0 = F0 + F8, DM(-18, I1) = R2;
      F8 = F0 * F4, R2 = DM(-16, I1);
      F12 = F1 * F5;
      F10 = F0 * F5, F8 = F8 + F12;
      F12 = F1 * F4;
      F12 = F2 * F7, F3 = F10 - F12;
      F11 = F3 * F6;
      F10 = F3 * F7, F1 = F11 + F12;
      F12 = F2 * F6, DM(-15, I1) = R1;
      F8 = F8 - F0, R3 = DM(1, I1);
      F8 = F8 * F3, R1 = DM(-13, I1);
      F2 = F10 - F12;
      F0 = F0 + F8, DM(-16, I1) = R2;
      F8 = F0 * F4, R2 = DM(-14, I1);
      F12 = F1 * F5;
      F10 = F0 * F5, F8 = F8 + F12;
      F12 = F1 * F4;
      F12 = F2 * F7, F3 = F10 - F12;
      F11 = F3 * F6;
      F10 = F3 * F7, F1 = F11 + F12;
      F12 = F2 * F6, DM(-13, I1) = R1;
      F8 = F8 - F0, R3 = DM(2, I1);
      F8 = F8 * F3, R1 = DM(-9, I1);
      F2 = F10 - F12;
      F0 = F0 + F8, DM(-14, I1) = R2;
      F8 = F0 * F4, R2 = DM(-12, I1);
      F12 = F1 * F5;
      F10 = F0 * F5, F8 = F8 + F12;
      F12 = F1 * F4;
      F12 = F2 * F7, F3 = F10 - F12;
      F11 = F3 * F6;
      F10 = F3 * F7, F1 = F11 + F12;
      F12 = F2 * F6, DM(-9, I1) = R1;
      F8 = F8 - F0, R3 = DM(3, I1);
      F8 = F8 * F3, R1 = DM(-7, I1);
      F2 = F10 - F12;
      F0 = F0 + F8, DM(-12, I1) = R2;
      F0 = F0 - F13, R3 = DM(8, I1);
      F0 = F0 * F3;
      F0 = F0 + F13;
      R6 = DM(14, I1);
      R7 = DM(15, I1);
      R4 = DM(16, I1);
      R5 = DM(17, I1);
      F8 = F0 * F4, R2 = DM(-8, I1);
      F12 = F1 * F5;
      F10 = F0 * F5, F8 = F8 + F12;
      F12 = F1 * F4;
      F12 = F2 * F7, F3 = F10 - F12;
      F11 = F3 * F6;
      F10 = F3 * F7, F1 = F11 + F12;
      F12 = F2 * F6, DM(-7, I1) = R1;
      F8 = F8 - F0, R3 = DM(4, I1);
      F8 = F8 * F3, R1 = DM(-5, I1);
      F2 = F10 - F12;
      F0 = F0 + F8, DM(-8, I1) = R2;
      F8 = F0 * F4, R2 = DM(-6, I1);
      F12 = F1 * F5;
      F10 = F0 * F5, F8 = F8 + F12;
      F12 = F1 * F4;
      F12 = F2 * F7, F3 = F10 - F12;
      F11 = F3 * F6;
      F10 = F3 * F7, F1 = F11 + F12;
      F12 = F2 * F6, DM(-5, I1) = R1;
      F8 = F8 - F0, R3 = DM(5, I1);
      F8 = F8 * F3, R1 = DM(-3, I1);
      F2 = F10 - F12;
      F0 = F0 + F8, DM(-6, I1) = R2;
      F8 = F0 * F4, R2 = DM(-4, I1);
      F12 = F1 * F5;
      F10 = F0 * F5, F8 = F8 + F12;
      F12 = F1 * F4;
      F12 = F2 * F7, F3 = F10 - F12;
      F11 = F3 * F6;
      F10 = F3 * F7, F1 = F11 + F12;
      F12 = F2 * F6, DM(-3, I1) = R1;
      F8 = F8 - F0, R3 = DM(6, I1);
      F8 = F8 * F3, R1 = DM(-1, I1);
      F2 = F10 - F12;
      F0 = F0 + F8, DM(-4, I1) = R2;
      F8 = F0 * F4, R2 = DM(-2, I1);
      F12 = F1 * F5;
      F10 = F0 * F5, F8 = F8 + F12;
      F12 = F1 * F4;
      F12 = F2 * F7, F3 = F10 - F12;
      F11 = F3 * F6;
      F10 = F3 * F7, F1 = F11 + F12;
      F12 = F2 * F6, DM(-1, I1) = R1;
      F8 = F8 - F0, R3 = DM(7, I1);
      F8 = F8 * F3;
      F2 = F10 - F12;
      F0 = F0 + F8, DM(-2, I1) = R2;
      F14 = F14 + F15;
      F0 = F0 - F13;
      F0 = F0 * F14;
      F0 = F0 + F13;
dlast:
      DM(I5, M6) = F0;
      R0 = DM(0x2e5260);
      DM(22, I2) = R0;
      R0 = DM(0x2e5264);
      DM(23, I2) = R0;
      R0 = DM(0x2e5268);
      DM(24, I2) = R0;
      R0 = DM(0x2e526c);
      DM(25, I2) = R0;
      R0 = DM(0x2e5270);
      DM(26, I2) = R0;
      R0 = DM(0x2e5274);
      DM(27, I2) = R0;
      R0 = DM(0x2e5278);
      DM(28, I2) = R0;
      R0 = DM(0x2e5284);
      DM(31, I2) = R0;
      R0 = DM(0x2e5288);
      DM(32, I2) = R0;
      R0 = DM(0x2e528c);
      DM(33, I2) = R0;
      R0 = DM(0x2e5290);
      DM(34, I2) = R0;
      R0 = DM(0x2e5294);
      DM(35, I2) = R0;
      R0 = DM(0x2e5298);
      DM(36, I2) = R0;
      R0 = DM(0x2e529c);
      DM(37, I2) = R0;
      R0 = DM(0x2e52a0);
      DM(38, I2) = R0;
      R0 = DM(0x2e52a4);
      DM(39, I2) = R0;
      JUMP 0xbed4d3;                    // return to shared FX
.disperse..end:
      .type disperse.,STT_FUNC;
