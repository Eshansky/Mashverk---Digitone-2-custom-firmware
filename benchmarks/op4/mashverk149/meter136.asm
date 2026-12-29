.SECTION/PM seg_pmco;
.GLOBAL meter136.;
meter136.:
      R0 = 0x258f68;
      I1 = R0;
      R0 = 0x2df984;
      I3 = R0;
      R9 = 0x10;
      R8 = 0x7fffffff;
      R10 = 0x2547bc;
.GLOBAL again.;
again.:
      R0 = 0x0;
      R1 = DM(I1, M6);
      LCNTR = 21, DO peakend UNTIL LCE;
      R1 = R1 AND R8;
      R0 = MAX(R0, R1), R1 = DM(I1, M6);
      R1 = R1 AND R8;
      R0 = MAX(R0, R1), R1 = DM(I1, M6);
      R1 = R1 AND R8;
peakend:
      R0 = MAX(R0, R1), R1 = DM(I1, M6);
      R1 = R1 AND R8;
      R0 = MAX(R0, R1);
      R12 = 0x3e7ffe00;                 // 0.24999237060546875
      R0 = MIN(R0, R12);
      R12 = 0x11;
      R0 = FIX F0 BY R12;
      I4 = R10;
      R1 = DM(0, I4);
      R12 = 0x5;
      COMP(R1,R12);
      IF EQ JUMP 0xbf4cd4;                   // -> free.
      R12 = 0x4;
      COMP(R1,R12);
      IF NE JUMP 0xbf4cd0;                   // -> busy.
      R1 = DM(3, I4);
      R1 = R1 AND R8;
      R12 = 0x37800000;
      COMP(R1,R12);
      IF LT JUMP 0xbf4cd4;                   // -> free.
.GLOBAL busy.;
busy.:
      R12 = 0x8000;
      R0 = R0 OR R12;
.GLOBAL free.;
free.:
      DM(I3, M6) = F0;
      R12 = 0x2c;
      R10 = R10 + R12;
      R9 = R9 - 1;
      IF NE JUMP 0xbf4c92;                   // -> again.
      R0 = 0x0;
      JUMP 0xbd8051;                    // guard telemetry
.meter136..end:
      .type meter136.,STT_FUNC;
