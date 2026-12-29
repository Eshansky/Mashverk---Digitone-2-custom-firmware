.SECTION/PM seg_pmco;
.GLOBAL ingress145.;
ingress145.:
      DM(0x200e8700) = R0;
      DM(0x200e8704) = R1;
      DM(0x200e8708) = R2;
      DM(0x200e870c) = R3;
      DM(0x200e8730) = R12;
      R3 = DM(0x200e8ad4);
      R3 = PASS R3;
      IF NE JUMP 0xbca019;                   // -> wr_ingress145_else_1.
      JUMP 0xbca09b;                         // -> nothing.
.GLOBAL wr_ingress145_else_1.;
wr_ingress145_else_1.:
      R0 = I0;
      DM(0x200e8740) = R0;
      R0 = I1;
      DM(0x200e8744) = R0;
      R2 = 0x0;
      DM(0x200e8ad4) = R2;
      R12 = 0x1;
      R0 = R3 AND R12;
      IF EQ JUMP 0xbca04b;                   // -> absent0.
      R0 = 0x20094400;
      I0 = R0;
      R1 = 0x25af68;
      I1 = R1;
      LCNTR = 64, DO ingressend0 UNTIL LCE;
      R0 = DM(0, I0);
      R1 = DM(I1, M6);
      F0 = F0 + F1;
      DM(-1, I1) = R0;
ingressend0:
      DM(I0, M6) = F2;
.GLOBAL absent0.;
absent0.:
      R12 = 0x2;
      R0 = R3 AND R12;
      IF EQ JUMP 0xbca06e;                   // -> absent1.
      R0 = 0x20094500;
      I0 = R0;
      R1 = 0x25b268;
      I1 = R1;
      LCNTR = 64, DO ingressend1 UNTIL LCE;
      R0 = DM(0, I0);
      R1 = DM(I1, M6);
      F0 = F0 + F1;
      DM(-1, I1) = R0;
ingressend1:
      DM(I0, M6) = F2;
.GLOBAL absent1.;
absent1.:
      R12 = 0x4;
      R0 = R3 AND R12;
      IF EQ JUMP 0xbca091;                   // -> absent2.
      R0 = 0x20094600;
      I0 = R0;
      R1 = 0x25b568;
      I1 = R1;
      LCNTR = 64, DO ingressend2 UNTIL LCE;
      R0 = DM(0, I0);
      R1 = DM(I1, M6);
      F0 = F0 + F1;
      DM(-1, I1) = R0;
ingressend2:
      DM(I0, M6) = F2;
.GLOBAL absent2.;
absent2.:
      R0 = DM(0x200e8740);
      I0 = R0;
      R0 = DM(0x200e8744);
      I1 = R0;
.GLOBAL nothing.;
nothing.:
      R0 = DM(0x200e8700);
      R1 = DM(0x200e8704);
      R2 = DM(0x200e8708);
      R3 = DM(0x200e870c);
      R12 = DM(0x200e8730);
      R15 = DM(0x257980);
      JUMP 0x1c1b57;                    // resume
.ingress145..end:
      .type ingress145.,STT_FUNC;
