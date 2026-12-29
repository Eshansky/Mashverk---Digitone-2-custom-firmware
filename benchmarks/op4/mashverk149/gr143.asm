.SECTION/PM seg_pmco;
.GLOBAL gr143.;
gr143.:
      R0 = 0x200e9700;
      I2 = R0;
      R6 = 0x0;
      R9 = 0x4;
.GLOBAL groups.;
groups.:
      R2 = DM(0, I2);
      DM(0, I2) = R6;
      R3 = DM(1, I2);
      DM(1, I2) = R6;
      R3 = LSHIFT R3 BY 4;
      R2 = R2 OR R3;
      R3 = DM(2, I2);
      DM(2, I2) = R6;
      R3 = LSHIFT R3 BY 8;
      R2 = R2 OR R3;
      R3 = DM(3, I2);
      DM(3, I2) = R6;
      R3 = LSHIFT R3 BY 12;
      R2 = R2 OR R3;
      DM(I1, M6) = F2;
      R12 = 0x10;
      R0 = R12 + R0;
      I2 = R0;
      R9 = R9 - 1;
      IF NE JUMP 0xbf4f09;                   // -> groups.
      DM(I1, M6) = F6;
      DM(I1, M6) = F6;
      JUMP 0xbd8121;                    // checksum
.gr143..end:
      .type gr143.,STT_FUNC;
