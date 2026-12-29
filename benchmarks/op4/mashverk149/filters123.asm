.SECTION/PM seg_pmco;
.GLOBAL filters123.;
filters123.:
      R12 = 0x8;
      COMP(R4,R12);
      IF LT JUMP 0xbcf60c;                   // -> old.
      R12 = 0xa;
      COMP(R4,R12);
      IF LE JUMP 0xbcf613;                   // -> custom.
.GLOBAL old.;
old.:
      R4 = 0x0;
      DM(7, I3) = R4;
      JUMP 0xbda195;                    // next voice
.GLOBAL custom.;
custom.:
      R5 = DM(7, I3);
      COMP(R4, R5);
      IF EQ JUMP 0xbcf631;                   // -> wr_filters123_else_1.
      R0 = 0x0;
      DM(0, I3) = R0;
      DM(1, I3) = R0;
      DM(2, I3) = R0;
      DM(3, I3) = R0;
      DM(4, I3) = R0;
      DM(5, I3) = R0;
      DM(6, I3) = R0;
      DM(8, I3) = R0;
      DM(9, I3) = R0;
      DM(30, I3) = R0;
      DM(7, I3) = R4;
.GLOBAL wr_filters123_else_1.;
wr_filters123_else_1.:
      R0 = LSHIFT R9 BY 2;
      R12 = 0x254a60;
      R0 = R12 + R0;
      I1 = R0;
      R0 = DM(0, I1);
      R0 = PASS R0;
      IF NE JUMP 0xbcf644;                   // -> wr_filters123_else_2.
      JUMP 0xbda195;                    // next voice
.GLOBAL wr_filters123_else_2.;
wr_filters123_else_2.:
      I4 = R0;
      I5 = R0;
      R12 = LSHIFT R9 BY 7;
      R13 = LSHIFT R9 BY 4;
      R12 = R12 + R13;
      R13 = LSHIFT R9 BY 1;
      R10 = R12 + R13;
      R4 = DM(4, I3);
      R5 = DM(5, I3);
      R1 = 0x1;
      R1 = LSHIFT R1 BY R9;
      R0 = DM(0x25c4b0);
      R0 = R0 AND R1;
      R0 = PASS R0;
      IF EQ JUMP 0xbcf666;                   // -> wr_filters123_else_3.
      R5 = 0x4;
.GLOBAL wr_filters123_else_3.;
wr_filters123_else_3.:
      R0 = DM(0x25c4ac);
      R0 = LSHIFT R0 BY -16;
      R0 = R0 AND R1;
      R0 = PASS R0;
      IF EQ JUMP 0xbcf698;                   // -> wr_filters123_else_4.
      R12 = 0x25c5ca;
      R0 = R12 + R10;
      R12 = 0x2;
      R1 = R0 AND R12;
      R12 = -0x4;
      R0 = R0 AND R12;
      I1 = R0;
      R6 = DM(0, I1);
      R1 = PASS R1;
      IF EQ JUMP 0xbcf688;                   // -> wr_filters123_else_5.
      R6 = LSHIFT R6 BY -16;
.GLOBAL wr_filters123_else_5.;
wr_filters123_else_5.:
      R12 = 0xffff;
      R6 = R6 AND R12;
      R6 = PASS R6;
      IF EQ JUMP 0xbcf692;                   // -> wr_filters123_else_6.
      R4 = 0x0;                         // 0.0
.GLOBAL wr_filters123_else_6.;
wr_filters123_else_6.:
      R5 = 0x1;
      R6 = 0x0;
      DM(6, I3) = R6;
.GLOBAL wr_filters123_else_4.;
wr_filters123_else_4.:
      R12 = 0x1;
      COMP(R5, R12);
      IF NE JUMP 0xbcf6fc;                   // -> wr_filters123_else_7.
      R12 = 0x25c5c0;
      R0 = R12 + R10;
      R12 = 0x2;
      R1 = R0 AND R12;
      R12 = -0x4;
      R0 = R0 AND R12;
      I1 = R0;
      R6 = DM(0, I1);
      R1 = PASS R1;
      IF EQ JUMP 0xbcf6b5;                   // -> wr_filters123_else_8.
      R6 = LSHIFT R6 BY -16;
.GLOBAL wr_filters123_else_8.;
wr_filters123_else_8.:
      R12 = 0xffff;
      R6 = R6 AND R12;
      R0 = LSHIFT R6 BY -8;
      R12 = 0x7f;
      R0 = MIN(R0, R12);
      R0 = LSHIFT R0 BY 2;
      R12 = 0x200e0c70;
      R0 = R12 + R0;
      I1 = R0;
      R6 = DM(0, I1);
      R7 = DM(6, I3);
      F7 = F7 + F6;
      DM(6, I3) = R7;
      R12 = 0x25c5c0;
      R0 = R12 + R10;
      R12 = 0x2;
      R1 = R0 AND R12;
      R12 = -0x4;
      R0 = R0 AND R12;
      I1 = R0;
      R6 = DM(0, I1);
      R1 = PASS R1;
      IF EQ JUMP 0xbcf6e8;                   // -> wr_filters123_else_9.
      R6 = LSHIFT R6 BY -16;
.GLOBAL wr_filters123_else_9.;
wr_filters123_else_9.:
      R12 = 0xffff;
      R6 = R6 AND R12;
      R6 = PASS R6;
      IF NE JUMP 0xbcf6f3;                   // -> wr_filters123_else_10.
      R7 = 0x3f800000;                  // 1.0
.GLOBAL wr_filters123_else_10.;
wr_filters123_else_10.:
      R12 = 0x3f800000;                 // 1.0
      COMP(F7, F12);
      IF LT JUMP 0xbcf6fc;                   // -> wr_filters123_else_11.
      R5 = 0x2;
.GLOBAL wr_filters123_else_11.;
wr_filters123_else_11.:
.GLOBAL wr_filters123_else_7.;
wr_filters123_else_7.:
      R12 = 0x2;
      COMP(R5, R12);
      IF NE JUMP 0xbcf742;                   // -> wr_filters123_else_12.
      R12 = 0x25c5c2;
      R0 = R12 + R10;
      R12 = 0x2;
      R1 = R0 AND R12;
      R12 = -0x4;
      R0 = R0 AND R12;
      I1 = R0;
      R6 = DM(0, I1);
      R1 = PASS R1;
      IF EQ JUMP 0xbcf719;                   // -> wr_filters123_else_13.
      R6 = LSHIFT R6 BY -16;
.GLOBAL wr_filters123_else_13.;
wr_filters123_else_13.:
      R12 = 0xffff;
      R6 = R6 AND R12;
      R0 = LSHIFT R6 BY -8;
      R12 = 0x7f;
      R0 = MIN(R0, R12);
      R0 = LSHIFT R0 BY 2;
      R12 = 0x200e0c70;
      R0 = R12 + R0;
      I1 = R0;
      R6 = DM(0, I1);
      F4 = F4 + F6;
      R12 = 0x3f800000;                 // 1.0
      F4 = MIN(F4, F12);
      R12 = 0x3f800000;                 // 1.0
      COMP(F4, F12);
      IF LT JUMP 0xbcf73f;                   // -> wr_filters123_else_14.
      R5 = 0x3;
.GLOBAL wr_filters123_else_14.;
wr_filters123_else_14.:
      JUMP 0xbcf7e9;                         // -> wr_filters123_fi_15.
.GLOBAL wr_filters123_else_12.;
wr_filters123_else_12.:
      R12 = 0x3;
      COMP(R5, R12);
      IF NE JUMP 0xbcf7aa;                   // -> wr_filters123_else_16.
      R12 = 0x25c5c4;
      R0 = R12 + R10;
      R12 = 0x2;
      R1 = R0 AND R12;
      R12 = -0x4;
      R0 = R0 AND R12;
      I1 = R0;
      R6 = DM(0, I1);
      R1 = PASS R1;
      IF EQ JUMP 0xbcf75f;                   // -> wr_filters123_else_17.
      R6 = LSHIFT R6 BY -16;
.GLOBAL wr_filters123_else_17.;
wr_filters123_else_17.:
      R12 = 0xffff;
      R6 = R6 AND R12;
      R0 = LSHIFT R6 BY -8;
      R12 = 0x7f;
      R0 = MIN(R0, R12);
      R0 = LSHIFT R0 BY 2;
      R12 = 0x200e0c70;
      R0 = R12 + R0;
      I1 = R0;
      R6 = DM(0, I1);
      R12 = 0x40a00000;                 // 5.0
      F6 = F6 * F12;
      R12 = 0x3f800000;                 // 1.0
      F6 = MIN(F6, F12);
      R12 = 0x25c5c6;
      R0 = R12 + R10;
      R12 = 0x2;
      R1 = R0 AND R12;
      R12 = -0x4;
      R0 = R0 AND R12;
      I1 = R0;
      R7 = DM(0, I1);
      R1 = PASS R1;
      IF EQ JUMP 0xbcf796;                   // -> wr_filters123_else_18.
      R7 = LSHIFT R7 BY -16;
.GLOBAL wr_filters123_else_18.;
wr_filters123_else_18.:
      R12 = 0xffff;
      R7 = R7 AND R12;
      R12 = -0x8;
      F7 = FLOAT R7 BY R12;
      R12 = 0x42fe0000;                 // 127.0
      F7 = MIN(F7, F12);
      R12 = 0x3c010204;                 // 0.007874015718698502
      F7 = F7 * F12;
      F7 = F7 - F4;
      F7 = F7 * F6;
      F4 = F4 + F7;
.GLOBAL wr_filters123_else_16.;
wr_filters123_else_16.:
      R12 = 0x4;
      COMP(R5, R12);
      IF NE JUMP 0xbcf7e9;                   // -> wr_filters123_else_19.
      R12 = 0x25c5c8;
      R0 = R12 + R10;
      R12 = 0x2;
      R1 = R0 AND R12;
      R12 = -0x4;
      R0 = R0 AND R12;
      I1 = R0;
      R6 = DM(0, I1);
      R1 = PASS R1;
      IF EQ JUMP 0xbcf7c7;                   // -> wr_filters123_else_20.
      R6 = LSHIFT R6 BY -16;
.GLOBAL wr_filters123_else_20.;
wr_filters123_else_20.:
      R12 = 0xffff;
      R6 = R6 AND R12;
      R0 = LSHIFT R6 BY -8;
      R12 = 0x7f;
      R0 = MIN(R0, R12);
      R0 = LSHIFT R0 BY 2;
      R12 = 0x200e0c70;
      R0 = R12 + R0;
      I1 = R0;
      R6 = DM(0, I1);
      F4 = F4 - F6;
      R12 = 0x0;                        // 0.0
      F4 = MAX(F4, F12);
      R4 = PASS R4;
      IF NE JUMP 0xbcf7e9;                   // -> wr_filters123_else_21.
      R5 = 0x0;
.GLOBAL wr_filters123_else_21.;
wr_filters123_else_21.:
.GLOBAL wr_filters123_else_19.;
wr_filters123_else_19.:
.GLOBAL wr_filters123_fi_15.;
wr_filters123_fi_15.:
      DM(4, I3) = R4;
      DM(5, I3) = R5;
      R12 = 0x25c5be;
      R0 = R12 + R10;
      R12 = 0x2;
      R1 = R0 AND R12;
      R12 = -0x4;
      R0 = R0 AND R12;
      I1 = R0;
      R5 = DM(0, I1);
      R1 = PASS R1;
      IF EQ JUMP 0xbcf804;                   // -> wr_filters123_else_22.
      R5 = LSHIFT R5 BY -16;
.GLOBAL wr_filters123_else_22.;
wr_filters123_else_22.:
      R12 = 0xffff;
      R5 = R5 AND R12;
      R12 = -0x8;
      F5 = FLOAT R5 BY R12;
      R12 = 0x42fe0000;                 // 127.0
      F5 = MIN(F5, F12);
      R12 = 0x3f800000;                 // 1.0
      F5 = F5 * F12;
      R12 = 0x42800000;                 // 64.0
      F5 = F5 - F12;
      R12 = 0x3fa00000;                 // 1.25
      F5 = F5 * F12;
      F4 = F4 * F5;
      R12 = 0x25c5ba;
      R0 = R12 + R10;
      R12 = 0x2;
      R1 = R0 AND R12;
      R12 = -0x4;
      R0 = R0 AND R12;
      I1 = R0;
      R5 = DM(0, I1);
      R1 = PASS R1;
      IF EQ JUMP 0xbcf835;                   // -> wr_filters123_else_23.
      R5 = LSHIFT R5 BY -16;
.GLOBAL wr_filters123_else_23.;
wr_filters123_else_23.:
      R12 = 0xffff;
      R5 = R5 AND R12;
      R12 = -0x8;
      F5 = FLOAT R5 BY R12;
      R12 = 0x42fe0000;                 // 127.0
      F5 = MIN(F5, F12);
      R12 = 0x3f800000;                 // 1.0
      F5 = F5 * F12;
      F4 = F4 + F5;
      R12 = 0x25c5d2;
      R0 = R12 + R10;
      R12 = 0x2;
      R1 = R0 AND R12;
      R12 = -0x4;
      R0 = R0 AND R12;
      I1 = R0;
      R6 = DM(0, I1);
      R1 = PASS R1;
      IF EQ JUMP 0xbcf85e;                   // -> wr_filters123_else_24.
      R6 = LSHIFT R6 BY -16;
.GLOBAL wr_filters123_else_24.;
wr_filters123_else_24.:
      R12 = 0xffff;
      R6 = R6 AND R12;
      R12 = -0x8;
      F6 = FLOAT R6 BY R12;
      R12 = 0x42fe0000;                 // 127.0
      F6 = MIN(F6, F12);
      R12 = 0x3c23d70a;                 // 0.009999999776482582
      F6 = F6 * F12;
      R12 = 0x3f800000;                 // 1.0
      F6 = MIN(F6, F12);
      R11 = LSHIFT R9 BY 1;
      R12 = 0x25c48e;
      R0 = R12 + R11;
      R12 = 0x2;
      R1 = R0 AND R12;
      R12 = -0x4;
      R0 = R0 AND R12;
      I1 = R0;
      R5 = DM(0, I1);
      R1 = PASS R1;
      IF EQ JUMP 0xbcf88e;                   // -> wr_filters123_else_25.
      R5 = LSHIFT R5 BY -16;
.GLOBAL wr_filters123_else_25.;
wr_filters123_else_25.:
      R12 = 0xffff;
      R5 = R5 AND R12;
      R12 = -0x8;
      F5 = FLOAT R5 BY R12;
      R12 = 0x42fe0000;                 // 127.0
      F5 = MIN(F5, F12);
      R12 = 0x42700000;                 // 60.0
      F5 = F5 - F12;
      R12 = 0x3f955555;                 // 1.1666666269302368
      F5 = F5 * F12;
      F5 = F5 * F6;
      F4 = F4 + F5;
      R12 = 0x0;                        // 0.0
      F4 = MAX(F4, F12);
      R12 = 0x42fe0000;                 // 127.0
      F4 = MIN(F4, F12);
      R0 = DM(30, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbcf8bc;                   // -> wr_filters123_else_26.
      R2 = DM(11, I3);
      F4 = F4 - F2;
      R12 = 0x3e6147ae;                 // 0.2199999988079071
      F4 = F4 * F12;
      F4 = F4 + F2;
.GLOBAL wr_filters123_else_26.;
wr_filters123_else_26.:
      DM(11, I3) = R4;
      R12 = 0x25c5b8;
      R0 = R12 + R10;
      R12 = 0x2;
      R1 = R0 AND R12;
      R12 = -0x4;
      R0 = R0 AND R12;
      I1 = R0;
      R5 = DM(0, I1);
      R1 = PASS R1;
      IF EQ JUMP 0xbcf8d5;                   // -> wr_filters123_else_27.
      R5 = LSHIFT R5 BY -16;
.GLOBAL wr_filters123_else_27.;
wr_filters123_else_27.:
      R12 = 0xffff;
      R5 = R5 AND R12;
      R12 = -0x8;
      F5 = FLOAT R5 BY R12;
      R12 = 0x42fe0000;                 // 127.0
      F5 = MIN(F5, F12);
      R12 = 0x3f800000;                 // 1.0
      F5 = F5 * F12;
      R0 = DM(30, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbcf8f4;                   // -> wr_filters123_else_28.
      R2 = DM(12, I3);
      F5 = F5 - F2;
      R12 = 0x3e6147ae;                 // 0.2199999988079071
      F5 = F5 * F12;
      F5 = F5 + F2;
.GLOBAL wr_filters123_else_28.;
wr_filters123_else_28.:
      DM(12, I3) = R5;
      R12 = 0x25c5bc;
      R0 = R12 + R10;
      R12 = 0x2;
      R1 = R0 AND R12;
      R12 = -0x4;
      R0 = R0 AND R12;
      I1 = R0;
      R6 = DM(0, I1);
      R1 = PASS R1;
      IF EQ JUMP 0xbcf90d;                   // -> wr_filters123_else_29.
      R6 = LSHIFT R6 BY -16;
.GLOBAL wr_filters123_else_29.;
wr_filters123_else_29.:
      R12 = 0xffff;
      R6 = R6 AND R12;
      R12 = -0x8;
      F6 = FLOAT R6 BY R12;
      R12 = 0x42fe0000;                 // 127.0
      F6 = MIN(F6, F12);
      R12 = 0x3c010204;                 // 0.007874015718698502
      F6 = F6 * F12;
      R0 = DM(30, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbcf92c;                   // -> wr_filters123_else_30.
      R2 = DM(13, I3);
      F6 = F6 - F2;
      R12 = 0x3e6147ae;                 // 0.2199999988079071
      F6 = F6 * F12;
      F6 = F6 + F2;
.GLOBAL wr_filters123_else_30.;
wr_filters123_else_30.:
      DM(13, I3) = R6;
      R0 = 0x1;
      DM(30, I3) = R0;
      R0 = DM(7, I3);
      R12 = 0xa;
      COMP(R0,R12);
      IF EQ JUMP 0xbcfc21;                   // -> acid.
      R12 = 0x3f800000;                 // 1.0
      F6 = F12 - F6;
      F6 = F6 * F6;
      R12 = 0x3f5c28f6;                 // 0.8600000143051147
      F6 = F6 * F12;
      R12 = 0x3d408312;                 // 0.04699999839067459
      F6 = F6 + F12;
      DM(14, I3) = R6;
      R12 = 0x9;
      COMP(R0,R12);
      IF EQ JUMP 0xbcf9d3;                   // -> dual.
      R12 = 0x42800000;                 // 64.0
      F5 = F5 - F12;
      R12 = -0x41a00000;                // -0.21875
      F5 = F5 * F12;
      R4 = DM(11, I3);
      R12 = 0x0;                        // 0.0
      F4 = MAX(F4, F12);
      R12 = 0x42fdff7d;                 // 126.9990005493164
      F4 = MIN(F4, F12);
      R0 = TRUNC F4;
      R12 = 0x0;
      F1 = FLOAT R0 BY R12;
      F1 = F4 - F1;
      R0 = LSHIFT R0 BY 4;
      R12 = 0x200e7400;
      R0 = R12 + R0;
      I1 = R0;
      R4 = DM(1, I1);
      R2 = DM(5, I1);
      F2 = F2 - F4;
      F2 = F1 * F2;
      F4 = F4 + F2;
      F4 = F4 + F5;
      DM(15, I3) = R4;
      R4 = DM(11, I3);
      R12 = 0x0;                        // 0.0
      F4 = MAX(F4, F12);
      R12 = 0x42fdff7d;                 // 126.9990005493164
      F4 = MIN(F4, F12);
      R0 = TRUNC F4;
      R12 = 0x0;
      F1 = FLOAT R0 BY R12;
      F1 = F4 - F1;
      R0 = LSHIFT R0 BY 4;
      R12 = 0x200e7400;
      R0 = R12 + R0;
      I1 = R0;
      R4 = DM(2, I1);
      R2 = DM(6, I1);
      F2 = F2 - F4;
      F2 = F1 * F2;
      F4 = F4 + F2;
      F4 = F4 + F5;
      DM(16, I3) = R4;
      R4 = DM(11, I3);
      R12 = 0x0;                        // 0.0
      F4 = MAX(F4, F12);
      R12 = 0x42fdff7d;                 // 126.9990005493164
      F4 = MIN(F4, F12);
      R0 = TRUNC F4;
      R12 = 0x0;
      F1 = FLOAT R0 BY R12;
      F1 = F4 - F1;
      R0 = LSHIFT R0 BY 4;
      R12 = 0x200e7400;
      R0 = R12 + R0;
      I1 = R0;
      R4 = DM(3, I1);
      R2 = DM(7, I1);
      F2 = F2 - F4;
      F2 = F1 * F2;
      F4 = F4 + F2;
      F4 = F4 + F5;
      DM(17, I3) = R4;
      JUMP 0xbcf9dc;                         // -> prepare.
.GLOBAL dual.;
dual.:
      DM(15, I3) = R4;
      R12 = 0x3e61c387;                 // 0.22047244012355804
      F5 = F5 * F12;
      F4 = F4 + F5;
      DM(16, I3) = R4;
.GLOBAL prepare.;
prepare.:
      R4 = DM(15, I3);
      R12 = 0x0;                        // 0.0
      F4 = MAX(F4, F12);
      R12 = 0x42fdff7d;                 // 126.9990005493164
      F4 = MIN(F4, F12);
      R0 = TRUNC F4;
      R12 = 0x0;
      F1 = FLOAT R0 BY R12;
      F1 = F4 - F1;
      R0 = LSHIFT R0 BY 4;
      R12 = 0x200e7400;
      R0 = R12 + R0;
      I1 = R0;
      R4 = DM(0, I1);
      R2 = DM(4, I1);
      F2 = F2 - F4;
      F2 = F1 * F2;
      F4 = F4 + F2;
      DM(18, I3) = R4;
      R3 = DM(14, I3);
      F3 = F3 + F4;
      DM(19, I3) = R3;
      F3 = F3 * F4;
      R12 = 0x3f800000;                 // 1.0
      F3 = F3 + F12;
      F11 = RECIPS F3;
      F3 = F3 * F11;
      R12 = 0x40000000;                 // 2.0
      F3 = F12 - F3;
      F3 = F3 * F11;
      DM(20, I3) = R3;
      R4 = DM(16, I3);
      R12 = 0x0;                        // 0.0
      F4 = MAX(F4, F12);
      R12 = 0x42fdff7d;                 // 126.9990005493164
      F4 = MIN(F4, F12);
      R0 = TRUNC F4;
      R12 = 0x0;
      F1 = FLOAT R0 BY R12;
      F1 = F4 - F1;
      R0 = LSHIFT R0 BY 4;
      R12 = 0x200e7400;
      R0 = R12 + R0;
      I1 = R0;
      R4 = DM(0, I1);
      R2 = DM(4, I1);
      F2 = F2 - F4;
      F2 = F1 * F2;
      F4 = F4 + F2;
      DM(21, I3) = R4;
      R3 = DM(14, I3);
      F3 = F3 + F4;
      DM(22, I3) = R3;
      F3 = F3 * F4;
      R12 = 0x3f800000;                 // 1.0
      F3 = F3 + F12;
      F11 = RECIPS F3;
      F3 = F3 * F11;
      R12 = 0x40000000;                 // 2.0
      F3 = F12 - F3;
      F3 = F3 * F11;
      DM(23, I3) = R3;
      R0 = DM(7, I3);
      R12 = 0x8;
      COMP(R0, R12);
      IF NE JUMP 0xbcfa98;                   // -> wr_filters123_else_31.
      R4 = DM(17, I3);
      R12 = 0x0;                        // 0.0
      F4 = MAX(F4, F12);
      R12 = 0x42fdff7d;                 // 126.9990005493164
      F4 = MIN(F4, F12);
      R0 = TRUNC F4;
      R12 = 0x0;
      F1 = FLOAT R0 BY R12;
      F1 = F4 - F1;
      R0 = LSHIFT R0 BY 4;
      R12 = 0x200e7400;
      R0 = R12 + R0;
      I1 = R0;
      R4 = DM(0, I1);
      R2 = DM(4, I1);
      F2 = F2 - F4;
      F2 = F1 * F2;
      F4 = F4 + F2;
      DM(24, I3) = R4;
      R3 = DM(14, I3);
      F3 = F3 + F4;
      DM(25, I3) = R3;
      F3 = F3 * F4;
      R12 = 0x3f800000;                 // 1.0
      F3 = F3 + F12;
      F11 = RECIPS F3;
      F3 = F3 * F11;
      R12 = 0x40000000;                 // 2.0
      F3 = F12 - F3;
      F3 = F3 * F11;
      DM(26, I3) = R3;
.GLOBAL wr_filters123_else_31.;
wr_filters123_else_31.:
      DM(29, I3) = R9;
      R0 = DM(7, I3);
      R12 = 0x9;
      COMP(R0,R12);
      IF EQ JUMP 0xbcfb7a;                   // -> two.
      R14 = DM(14, I3);
      R12 = -0x402ccccd;                // -1.649999976158142
      F0 = F14 * F12;
      R12 = 0x40233333;                 // 2.549999952316284
      F0 = F0 + F12;
      F14 = F14 * F0;
      R6 = DM(0, I3);
      R7 = DM(1, I3);
      R8 = DM(2, I3);
      R9 = DM(3, I3);
      R10 = DM(8, I3);
      R11 = DM(9, I3);
      R4 = DM(18, I3);
      R15 = DM(21, I3);
      LCNTR = 32, DO resend3 UNTIL LCE;
      R5 = DM(I4,M6);
      R12 = 0x7f800000;
      R0 = R5 AND R12;
      COMP(R0,R12);
      IF EQ R5 = R5 - R5;
      R0 = 0x40800000;                  // 4.0
      F5 = CLIP F5 BY F0;
      R13 = 0x0;                        // 0.0
      R1 = DM(19, I3);
      F1 = F6 * F1;
      F2 = F5 - F7;
      F2 = F2 - F1;
      R1 = DM(20, I3);
      F2 = F2 * F1;
      F2 = F2 * F4;
      F3 = F6 + F2;
      F6 = F3 + F2;
      F2 = F3 * F4;
      F7 = F7 + F2;
      F7 = F7 + F2;
      F13 = F13 + F3;
      R1 = DM(22, I3);
      F1 = F8 * F1;
      F2 = F5 - F9;
      F2 = F2 - F1;
      R1 = DM(23, I3);
      F2 = F2 * F1;
      F2 = F2 * F15;
      F3 = F8 + F2;
      F8 = F3 + F2;
      F2 = F3 * F15;
      F9 = F9 + F2;
      F9 = F9 + F2;
      F13 = F13 + F3;
      R1 = DM(25, I3);
      F1 = F10 * F1;
      F2 = F5 - F11;
      F2 = F2 - F1;
      R1 = DM(26, I3);
      F2 = F2 * F1;
      R0 = DM(24, I3);
      F2 = F2 * F0;
      F3 = F10 + F2;
      F10 = F3 + F2;
      F2 = F3 * F0;
      F11 = F11 + F2;
      F11 = F11 + F2;
      R12 = 0x3ef5c28f;                 // 0.47999998927116394
      F3 = F3 * F12;
      F13 = F13 + F3;
      F13 = F13 * F14;
      R12 = 0x3f9d70a4;                 // 1.2300000190734863
      F13 = F13 * F12;
      R12 = 0x3f7ae148;                 // 0.9800000190734863
      F13 = CLIP F13 BY F12;
resend3:
      DM(I5, M6) = F13;
      DM(0, I3) = R6;
      DM(1, I3) = R7;
      DM(2, I3) = R8;
      DM(3, I3) = R9;
      DM(8, I3) = R10;
      DM(9, I3) = R11;
      R9 = DM(29, I3);
      JUMP 0xbda195;                    // next voice
.GLOBAL two.;
two.:
      R14 = DM(14, I3);
      R12 = -0x410a3d71;                // -0.47999998927116394
      F0 = F14 * F12;
      R12 = 0x3fb1eb85;                 // 1.3899999856948853
      F0 = F0 + F12;
      F14 = F14 * F0;
      R6 = DM(0, I3);
      R7 = DM(1, I3);
      R8 = DM(2, I3);
      R9 = DM(3, I3);
      R4 = DM(18, I3);
      R15 = DM(21, I3);
      R10 = DM(19, I3);
      R11 = DM(22, I3);
      LCNTR = 32, DO resend2 UNTIL LCE;
      R5 = DM(I4,M6);
      R12 = 0x7f800000;
      R0 = R5 AND R12;
      COMP(R0,R12);
      IF EQ R5 = R5 - R5;
      R0 = 0x40800000;                  // 4.0
      F5 = CLIP F5 BY F0;
      R13 = 0x0;                        // 0.0
      F1 = F6 * F10;
      F2 = F5 - F7;
      F2 = F2 - F1;
      R1 = DM(20, I3);
      F2 = F2 * F1;
      F2 = F2 * F4;
      F3 = F6 + F2;
      F6 = F3 + F2;
      F2 = F3 * F4;
      F7 = F7 + F2;
      F7 = F7 + F2;
      F13 = F13 + F3;
      F1 = F8 * F11;
      F2 = F5 - F9;
      F2 = F2 - F1;
      R1 = DM(23, I3);
      F2 = F2 * F1;
      F2 = F2 * F15;
      F3 = F8 + F2;
      F8 = F3 + F2;
      F2 = F3 * F15;
      F9 = F9 + F2;
      F9 = F9 + F2;
      F13 = F13 + F3;
      F13 = F13 * F14;
      R12 = 0x3f70a3d7;                 // 0.9399999976158142
      F13 = F13 * F12;
      R12 = 0x3efae148;                 // 0.49000000953674316
      F5 = F5 * F12;
      F13 = F13 + F5;
      R12 = 0x3f7ae148;                 // 0.9800000190734863
      F13 = CLIP F13 BY F12;
resend2:
      DM(I5, M6) = F13;
      DM(0, I3) = R6;
      DM(1, I3) = R7;
      DM(2, I3) = R8;
      DM(3, I3) = R9;
      R9 = DM(29, I3);
      JUMP 0xbda195;                    // next voice
.GLOBAL acid.;
acid.:
      R12 = 0x0;                        // 0.0
      F4 = MAX(F4, F12);
      R12 = 0x42fdff7d;                 // 126.9990005493164
      F4 = MIN(F4, F12);
      R0 = TRUNC F4;
      R12 = 0x0;
      F1 = FLOAT R0 BY R12;
      F1 = F4 - F1;
      R0 = LSHIFT R0 BY 4;
      R12 = 0x200e7400;
      R0 = R12 + R0;
      I1 = R0;
      R4 = DM(0, I1);
      R2 = DM(4, I1);
      F2 = F2 - F4;
      F2 = F1 * F2;
      F4 = F4 + F2;
      R12 = 0x3f800000;                 // 1.0
      F7 = F4 + F12;
      F11 = RECIPS F7;
      F7 = F7 * F11;
      R12 = 0x40000000;                 // 2.0
      F7 = F12 - F7;
      F7 = F7 * F11;
      F4 = F4 * F7;
      R12 = 0x407dc28f;                 // 3.9649999141693115
      F6 = F6 * F12;
      R12 = 0x3d61c387;                 // 0.05511811003088951
      F5 = F5 * F12;
      R12 = 0x3f800000;                 // 1.0
      F5 = F5 + F12;
      F8 = F4 * F4;
      F8 = F8 * F8;
      F8 = F8 * F6;
      F8 = F8 + F12;
      F11 = RECIPS F8;
      F8 = F8 * F11;
      R12 = 0x40000000;                 // 2.0
      F8 = F12 - F8;
      F8 = F8 * F11;
      F10 = F6 * F7;
      R12 = 0x3e3851ec;                 // 0.18000000715255737
      F7 = F5 * F12;
      R12 = 0x3f51eb85;                 // 0.8199999928474426
      F7 = F7 + F12;
      F11 = RECIPS F7;
      F7 = F7 * F11;
      R12 = 0x40000000;                 // 2.0
      F7 = F12 - F7;
      F7 = F7 * F11;
      R12 = -0x416b851f;                // -0.28999999165534973
      F11 = F5 * F12;
      R12 = 0x3fa51eb8;                 // 1.2899999618530273
      F11 = F11 + F12;
      R12 = 0x3e851eb8;                 // 0.25999999046325684
      F11 = MAX(F11, F12);
      F11 = F6 * F11;
      R12 = 0x3f800000;                 // 1.0
      F11 = F11 + F12;
      F11 = F11 * F7;
      DM(28, I3) = R11;
      DM(27, I3) = R5;
      R13 = DM(0, I3);
      R1 = DM(1, I3);
      R2 = DM(2, I3);
      R3 = DM(3, I3);
      R0 = R13 OR R1;
      R0 = R0 OR R2;
      R0 = R0 OR R3;
      IF NE JUMP 0xbcfd0c;                   // -> running.
      R5 = DM(0, I4);
      R0 = R0 OR R5, R5 = DM(1, I4);
      R0 = R0 OR R5, R5 = DM(2, I4);
      R0 = R0 OR R5, R5 = DM(3, I4);
      R0 = R0 OR R5, R5 = DM(4, I4);
      R0 = R0 OR R5, R5 = DM(5, I4);
      R0 = R0 OR R5, R5 = DM(6, I4);
      R0 = R0 OR R5, R5 = DM(7, I4);
      R0 = R0 OR R5, R5 = DM(8, I4);
      R0 = R0 OR R5, R5 = DM(9, I4);
      R0 = R0 OR R5, R5 = DM(10, I4);
      R0 = R0 OR R5, R5 = DM(11, I4);
      R0 = R0 OR R5, R5 = DM(12, I4);
      R0 = R0 OR R5, R5 = DM(13, I4);
      R0 = R0 OR R5, R5 = DM(14, I4);
      R0 = R0 OR R5, R5 = DM(15, I4);
      R0 = R0 OR R5, R5 = DM(16, I4);
      R0 = R0 OR R5, R5 = DM(17, I4);
      R0 = R0 OR R5, R5 = DM(18, I4);
      R0 = R0 OR R5, R5 = DM(19, I4);
      R0 = R0 OR R5, R5 = DM(20, I4);
      R0 = R0 OR R5, R5 = DM(21, I4);
      R0 = R0 OR R5, R5 = DM(22, I4);
      R0 = R0 OR R5, R5 = DM(23, I4);
      R0 = R0 OR R5, R5 = DM(24, I4);
      R0 = R0 OR R5, R5 = DM(25, I4);
      R0 = R0 OR R5, R5 = DM(26, I4);
      R0 = R0 OR R5, R5 = DM(27, I4);
      R0 = R0 OR R5, R5 = DM(28, I4);
      R0 = R0 OR R5, R5 = DM(29, I4);
      R0 = R0 OR R5, R5 = DM(30, I4);
      R0 = R0 OR R5, R5 = DM(31, I4);
      R0 = R0 OR R5;
      IF EQ JUMP 0xbda195;              // silent
.GLOBAL running.;
running.:
      R7 = DM(27, I3);
      R14 = DM(28, I3);
      F15 = PASS F7;
      R12 = 0x3f800000;                 // 1.0
      F15 = F15 - F12;
      R12 = 0x3d54fdf4;                 // 0.052000001072883606
      F15 = F15 * F12;
      R12 = 0x3e6b851f;                 // 0.23000000417232513
      F15 = MIN(F15, F12);
      R0 = DM(13, I3);
      R12 = 0x3d6d9168;                 // 0.057999998331069946
      F0 = F0 * F12;
      F15 = MAX(F15, F0);
      LCNTR = 32, DO acidlast UNTIL LCE;
      R5 = DM(I4,M6);
      R12 = 0x7f800000;
      R0 = R5 AND R12;
      COMP(R0,R12);
      IF EQ R5 = R5 - R5;
      R0 = 0x40800000;                  // 4.0
      F5 = CLIP F5 BY F0;
      F5 = F5 * F7;
      F6 = F13 * F4;
      F6 = F6 + F1;
      F6 = F6 * F4;
      F6 = F6 + F2;
      F6 = F6 * F4;
      F6 = F6 + F3;
      F6 = F6 * F10;
      F5 = F5 - F6;
      F5 = F5 * F8;
      F6 = F5 * F5;
      F6 = F6 * F15;
      R12 = 0x3f800000;                 // 1.0
      F6 = F6 + F12;
      F11 = RECIPS F6;
      F6 = F6 * F11;
      R12 = 0x40000000;                 // 2.0
      F6 = F12 - F6;
      F6 = F6 * F11;
      F5 = F5 * F6;
      F6 = F5 - F13;
      F6 = F6 * F4;
      F5 = F13 + F6;
      F13 = F5 + F6;
      F6 = F5 - F1;
      F6 = F6 * F4;
      F5 = F1 + F6;
      F1 = F5 + F6;
      F6 = F5 - F2;
      F6 = F6 * F4;
      F5 = F2 + F6;
      F2 = F5 + F6;
      F6 = F5 - F3;
      F6 = F6 * F4;
      F5 = F3 + F6;
      F3 = F5 + F6;
      F5 = F5 * F14;
      R0 = 0x3f7ae148;                  // 0.9800000190734863
      F5 = CLIP F5 BY F0;
acidlast:
      DM(I5, M6) = F5;
      DM(0, I3) = R13;
      DM(1, I3) = R1;
      DM(2, I3) = R2;
      DM(3, I3) = R3;
      JUMP 0xbda195;                    // next voice
.filters123..end:
      .type filters123.,STT_FUNC;
