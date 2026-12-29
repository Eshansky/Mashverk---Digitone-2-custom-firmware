.SECTION/PM seg_pmco;
.GLOBAL fold123.;
fold123.:
      R1 = DM(11, I2);
      R12 = 0x0;
      F1 = FLOAT R1 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F1 = F1 * F12;
      F1 = F1 * F1;
      R12 = 0x41d80000;                 // 27.0
      F1 = F1 * F12;
      R12 = 0x3f800000;                 // 1.0
      F1 = F1 + F12;
      DM(31, I2) = R1;
      R1 = DM(12, I2);
      R12 = 0x0;
      F1 = FLOAT R1 BY R12;
      R12 = 0x3c418306;                 // 0.011811023578047752
      F1 = F1 * F12;
      R12 = -0x40be7cfa;                // -0.7559055089950562
      F1 = F1 + F12;
      DM(32, I2) = R1;
      R1 = DM(13, I2);
      R12 = 0x0;
      F1 = FLOAT R1 BY R12;
      R12 = 0x3b810204;                 // 0.003937007859349251
      F1 = F1 * F12;
      DM(33, I2) = R1;
      R0 = DM(14, I2);
      R0 = LSHIFT R0 BY 4;
      R12 = 0x2009e400;
      R0 = R12 + R0;
      I1 = R0;
      R1 = DM(1, I1);
      DM(34, I2) = R1;
      R0 = DM(15, I2);
      R0 = LSHIFT R0 BY 4;
      R0 = R12 + R0;
      I1 = R0;
      R1 = DM(0, I1);
      R0 = DM(15, I2);
      R0 = PASS R0;
      IF NE JUMP 0xbce254;                   // -> wr_fold123_else_1.
      R1 = 0x0;
.GLOBAL wr_fold123_else_1.;
wr_fold123_else_1.:
      DM(35, I2) = R1;
      R1 = DM(16, I2);
      R12 = 0x0;
      F1 = FLOAT R1 BY R12;
      R12 = 0x3e912245;                 // 0.28346458077430725
      F1 = F1 * F12;
      R12 = -0x3e6eddbb;                // -18.141733169555664
      F1 = F1 + F12;
      DM(36, I2) = R1;
      R0 = DM(17, I2);
      R0 = LSHIFT R0 BY 4;
      R12 = 0x2009e400;
      R0 = R12 + R0;
      I1 = R0;
      R1 = DM(2, I1);
      DM(37, I2) = R1;
      R8 = DM(19, I2);
      R10 = DM(22, I2);
      R11 = DM(23, I2);
      R13 = DM(24, I2);
      R14 = DM(25, I2);
      R9 = 0x20;
.GLOBAL wr_fold123_loop_2.;
wr_fold123_loop_2.:
      R5 = DM(I4,M6);
      R12 = 0x7f800000;
      R0 = R5 AND R12;
      COMP(R0,R12);
      IF EQ R5 = R5 - R5;
      R12 = -0x3f800000;                // -4.0
      F5 = MAX(F5, F12);
      R12 = 0x40800000;                 // 4.0
      F5 = MIN(F5, F12);
      R1 = DM(35, I2);
      F2 = F5 - F10;
      F2 = F2 * F1;
      F10 = F10 + F2;
      R1 = PASS R1;
      IF NE JUMP 0xbce2a2;                   // -> wr_fold123_else_3.
      R10 = 0x0;
.GLOBAL wr_fold123_else_3.;
wr_fold123_else_3.:
      F2 = F5 - F10;
      R12 = 0x0;                        // 0.0
      F3 = F12 - F2;
      F3 = MAX(F3, F2);
      F3 = F3 - F11;
      R1 = DM(37, I2);
      R12 = 0x0;                        // 0.0
      COMP(F3, F12);
      IF LE JUMP 0xbce2b6;                   // -> wr_fold123_else_4.
      R1 = 0x3c75c28f;                  // 0.014999999664723873
.GLOBAL wr_fold123_else_4.;
wr_fold123_else_4.:
      F3 = F3 * F1;
      F11 = F11 + F3;
      R1 = DM(36, I2);
      F3 = F11 * F1;
      R1 = DM(31, I2);
      F3 = F3 + F1;
      R12 = 0x3f800000;                 // 1.0
      F3 = MAX(F3, F12);
      R12 = 0x42000000;                 // 32.0
      F3 = MIN(F3, F12);
      F2 = F2 * F3;
      R3 = DM(32, I2);
      F2 = F2 + F3;
      R12 = 0x3e800000;                 // 0.25
      F2 = F2 * F12;
      R12 = 0x42908000;                 // 72.25
      F2 = F2 + F12;
      R0 = TRUNC F2;
      R12 = 0x0;
      F1 = FLOAT R0 BY R12;
      F2 = F2 - F1;
      R12 = 0x3f000000;                 // 0.5
      F2 = F2 - F12;
      R12 = 0x0;                        // 0.0
      F1 = F12 - F2;
      F1 = MAX(F1, F2);
      R12 = -0x3f800000;                // -4.0
      F1 = F1 * F12;
      R12 = 0x3f800000;                 // 1.0
      F1 = F1 + F12;
      F2 = F1 * F1;
      F2 = F2 - F12;
      R4 = DM(33, I2);
      F2 = F2 * F4;
      F2 = F2 * F1;
      F1 = F1 - F2;
      F2 = F3 * F3;
      F2 = F2 - F12;
      F2 = F2 * F4;
      F2 = F2 * F3;
      F3 = F3 - F2;
      F1 = F1 - F3;
      F1 = F1 - F13;
      R2 = 0x3b51b717;                  // 0.0031999999191612005
      F2 = F2 * F1;
      F13 = F13 + F2;
      F1 = F1 - F14;
      R2 = DM(34, I2);
      F1 = F1 * F2;
      F14 = F14 + F1;
      R2 = 0x3eeb851f;                  // 0.46000000834465027
      F1 = F14 * F2;
      R7 = DM(21, I2);
      F8 = F8 + F7;
      F1 = F1 - F5;
      F1 = F1 * F8;
      F1 = F1 + F5;
      R12 = -0x3f800000;                // -4.0
      F1 = MAX(F1, F12);
      R12 = 0x40800000;                 // 4.0
      F1 = MIN(F1, F12);
      DM(I5, M6) = F1;
      R9 = R9 - 1;
      IF NE JUMP 0xbce282;                   // -> wr_fold123_loop_2.
      DM(22, I2) = R10;
      DM(23, I2) = R11;
      DM(24, I2) = R13;
      DM(25, I2) = R14;
      JUMP 0xbed4d3;                    // fxreturn
.fold123..end:
      .type fold123.,STT_FUNC;
