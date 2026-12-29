.SECTION/PM seg_pmco;
.GLOBAL sends145.;
sends145.:
      R1 = DM(19, I0);
      R12 = 0x7f;
      R1 = R1 AND R12;
      IF EQ JUMP 0xbc9e30;                   // -> nosend0.
      R12 = 0x0;
      F1 = FLOAT R1 BY R12;
      R12 = 0x3b094d42;                 // 0.0020950590260326862
      F1 = F1 * F12;
      F1 = F1 * F1;
      I1 = R7;
      R4 = 0x20094400;
      I4 = R4;
      LCNTR = 64, DO addsend0 UNTIL LCE;
      R0 = DM(I1, M6);
      F0 = F0 * F1, R3 = DM(0,I4);
      F0 = F0 + F3;
addsend0:
      DM(I4, M6) = F0;
      R0 = DM(0x200e8ad4);
      R12 = 0x1;
      R0 = R0 OR R12;
      DM(0x200e8ad4) = R0;
.GLOBAL nosend0.;
nosend0.:
      R1 = DM(20, I0);
      R12 = 0x7f;
      R1 = R1 AND R12;
      IF EQ JUMP 0xbc9e60;                   // -> nosend1.
      R12 = 0x0;
      F1 = FLOAT R1 BY R12;
      R12 = 0x3b094d42;                 // 0.0020950590260326862
      F1 = F1 * F12;
      F1 = F1 * F1;
      I1 = R7;
      R4 = 0x20094500;
      I4 = R4;
      LCNTR = 64, DO addsend1 UNTIL LCE;
      R0 = DM(I1, M6);
      F0 = F0 * F1, R3 = DM(0,I4);
      F0 = F0 + F3;
addsend1:
      DM(I4, M6) = F0;
      R0 = DM(0x200e8ad4);
      R12 = 0x2;
      R0 = R0 OR R12;
      DM(0x200e8ad4) = R0;
.GLOBAL nosend1.;
nosend1.:
      R1 = DM(21, I0);
      R12 = 0x7f;
      R1 = R1 AND R12;
      IF EQ JUMP 0xbc9e90;                   // -> nosend2.
      R12 = 0x0;
      F1 = FLOAT R1 BY R12;
      R12 = 0x3b094d42;                 // 0.0020950590260326862
      F1 = F1 * F12;
      F1 = F1 * F1;
      I1 = R7;
      R4 = 0x20094600;
      I4 = R4;
      LCNTR = 64, DO addsend2 UNTIL LCE;
      R0 = DM(I1, M6);
      F0 = F0 * F1, R3 = DM(0,I4);
      F0 = F0 + F3;
addsend2:
      DM(I4, M6) = F0;
      R0 = DM(0x200e8ad4);
      R12 = 0x4;
      R0 = R0 OR R12;
      DM(0x200e8ad4) = R0;
.GLOBAL nosend2.;
nosend2.:
      JUMP 0xbf65cc;                    // next group
.sends145..end:
      .type sends145.,STT_FUNC;
