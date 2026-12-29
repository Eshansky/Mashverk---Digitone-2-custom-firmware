.SECTION/PM seg_pmco;
.GLOBAL wr_filter.;
wr_filter.:
      R9 = 0x0;
.GLOBAL wr_flt_track_1.;
wr_flt_track_1.:
      R0 = LSHIFT R9 BY 7;
      R12 = 0x2def00;
      R0 = R12 + R0;
      I3 = R0;
      R11 = LSHIFT R9 BY 1;
      R12 = 0x25c540;
      R0 = R12 + R11;
      R12 = 0x2;
      R1 = R0 AND R12;
      R12 = -0x4;
      R0 = R0 AND R12;
      I1 = R0;
      R4 = DM(0, I1);
      R1 = PASS R1;
      IF EQ JUMP 0xbd9a26;                   // -> wr_flt_else_3.
      R4 = LSHIFT R4 BY -16;
.GLOBAL wr_flt_else_3.;
wr_flt_else_3.:
      R12 = 0xffff;
      R4 = R4 AND R12;
      R12 = 0x7;
      COMP(R4, R12);
      IF NE JUMP 0xbd9d84;                   // -> wr_flt_else_4.
      R12 = LSHIFT R9 BY 7;
      R13 = LSHIFT R9 BY 4;
      R12 = R12 + R13;
      R13 = LSHIFT R9 BY 1;
      R10 = R12 + R13;
      R0 = LSHIFT R9 BY 2;
      R12 = 0x254a60;
      R0 = R12 + R0;
      I4 = R0;
      R0 = DM(0, I4);
      R0 = PASS R0;
      IF NE JUMP 0xbd9a4f;                   // -> wr_flt_else_5.
      JUMP 0xbda195;                         // -> wr_flt_next_2.
.GLOBAL wr_flt_else_5.;
wr_flt_else_5.:
      I4 = R0;
      I5 = R0;
      R11 = DM(7, I3);
      R12 = 0x2;
      COMP(R11, R12);
      IF EQ JUMP 0xbd9a6b;                   // -> wr_flt_else_6.
      R4 = 0x0;
      DM(0, I3) = R4;
      DM(1, I3) = R4;
      DM(2, I3) = R4;
      DM(3, I3) = R4;
      DM(4, I3) = R4;
      DM(7, I3) = R4;
      R11 = 0x0;
.GLOBAL wr_flt_else_6.;
wr_flt_else_6.:
      R12 = 0x25c5be;
      R0 = R12 + R10;
      R12 = 0x2;
      R1 = R0 AND R12;
      R12 = -0x4;
      R0 = R0 AND R12;
      I1 = R0;
      R6 = DM(0, I1);
      R1 = PASS R1;
      IF EQ JUMP 0xbd9a82;                   // -> wr_flt_else_7.
      R6 = LSHIFT R6 BY -16;
.GLOBAL wr_flt_else_7.;
wr_flt_else_7.:
      R12 = 0xffff;
      R6 = R6 AND R12;
      R6 = LSHIFT R6 BY -8;
      R12 = 0x7f;
      R6 = MIN(R6, R12);
      R6 = LSHIFT R6 BY 4;
      R12 = 0x200e0270;
      R6 = R12 + R6;
      I1 = R6;
      R5 = DM(0, I1);
      R6 = DM(1, I1);
      R11 = PASS R11;
      IF EQ JUMP 0xbd9ab2;                   // -> wr_flt_else_8.
      R4 = DM(8, I3);
      F5 = F5 - F4;
      R12 = 0x3e800000;                 // 0.25
      F5 = F5 * F12;
      F5 = F5 + F4;
      F4 = F5 * F5;
      R12 = 0x2edbe6ff;                 // 1.000000013351432e-10
      COMP(F4, F12);
      IF GE JUMP 0xbd9ab2;                   // -> wr_flt_else_9.
      R5 = 0x0;
.GLOBAL wr_flt_else_9.;
wr_flt_else_9.:
.GLOBAL wr_flt_else_8.;
wr_flt_else_8.:
      DM(8, I3) = R5;
      R11 = PASS R11;
      IF EQ JUMP 0xbd9ac0;                   // -> wr_flt_else_10.
      R4 = DM(11, I3);
      F6 = F6 - F4;
      R12 = 0x3e800000;                 // 0.25
      F6 = F6 * F12;
      F6 = F6 + F4;
.GLOBAL wr_flt_else_10.;
wr_flt_else_10.:
      DM(11, I3) = R6;
      R12 = 0x25c5c4;
      R0 = R12 + R10;
      R12 = 0x2;
      R1 = R0 AND R12;
      R12 = -0x4;
      R0 = R0 AND R12;
      I1 = R0;
      R6 = DM(0, I1);
      R1 = PASS R1;
      IF EQ JUMP 0xbd9ad9;                   // -> wr_flt_else_11.
      R6 = LSHIFT R6 BY -16;
.GLOBAL wr_flt_else_11.;
wr_flt_else_11.:
      R12 = 0xffff;
      R6 = R6 AND R12;
      R6 = LSHIFT R6 BY -8;
      R12 = 0x7f;
      R6 = MIN(R6, R12);
      R6 = LSHIFT R6 BY 4;
      R12 = 0x200e0270;
      R6 = R12 + R6;
      I1 = R6;
      R5 = DM(0, I1);
      R6 = DM(1, I1);
      R11 = PASS R11;
      IF EQ JUMP 0xbd9b09;                   // -> wr_flt_else_12.
      R4 = DM(9, I3);
      F5 = F5 - F4;
      R12 = 0x3e800000;                 // 0.25
      F5 = F5 * F12;
      F5 = F5 + F4;
      F4 = F5 * F5;
      R12 = 0x2edbe6ff;                 // 1.000000013351432e-10
      COMP(F4, F12);
      IF GE JUMP 0xbd9b09;                   // -> wr_flt_else_13.
      R5 = 0x0;
.GLOBAL wr_flt_else_13.;
wr_flt_else_13.:
.GLOBAL wr_flt_else_12.;
wr_flt_else_12.:
      DM(9, I3) = R5;
      R11 = PASS R11;
      IF EQ JUMP 0xbd9b17;                   // -> wr_flt_else_14.
      R4 = DM(12, I3);
      F6 = F6 - F4;
      R12 = 0x3e800000;                 // 0.25
      F6 = F6 * F12;
      F6 = F6 + F4;
.GLOBAL wr_flt_else_14.;
wr_flt_else_14.:
      DM(12, I3) = R6;
      R12 = 0x25c5c8;
      R0 = R12 + R10;
      R12 = 0x2;
      R1 = R0 AND R12;
      R12 = -0x4;
      R0 = R0 AND R12;
      I1 = R0;
      R6 = DM(0, I1);
      R1 = PASS R1;
      IF EQ JUMP 0xbd9b30;                   // -> wr_flt_else_15.
      R6 = LSHIFT R6 BY -16;
.GLOBAL wr_flt_else_15.;
wr_flt_else_15.:
      R12 = 0xffff;
      R6 = R6 AND R12;
      R6 = LSHIFT R6 BY -8;
      R12 = 0x7f;
      R6 = MIN(R6, R12);
      R6 = LSHIFT R6 BY 4;
      R12 = 0x200e0270;
      R6 = R12 + R6;
      I1 = R6;
      R5 = DM(0, I1);
      R6 = DM(1, I1);
      R11 = PASS R11;
      IF EQ JUMP 0xbd9b60;                   // -> wr_flt_else_16.
      R4 = DM(10, I3);
      F5 = F5 - F4;
      R12 = 0x3e800000;                 // 0.25
      F5 = F5 * F12;
      F5 = F5 + F4;
      F4 = F5 * F5;
      R12 = 0x2edbe6ff;                 // 1.000000013351432e-10
      COMP(F4, F12);
      IF GE JUMP 0xbd9b60;                   // -> wr_flt_else_17.
      R5 = 0x0;
.GLOBAL wr_flt_else_17.;
wr_flt_else_17.:
.GLOBAL wr_flt_else_16.;
wr_flt_else_16.:
      DM(10, I3) = R5;
      R11 = PASS R11;
      IF EQ JUMP 0xbd9b6e;                   // -> wr_flt_else_18.
      R4 = DM(13, I3);
      F6 = F6 - F4;
      R12 = 0x3e800000;                 // 0.25
      F6 = F6 * F12;
      F6 = F6 + F4;
.GLOBAL wr_flt_else_18.;
wr_flt_else_18.:
      DM(13, I3) = R6;
      R4 = DM(8, I3);
      R5 = DM(9, I3);
      R4 = R4 OR R5;
      R5 = DM(10, I3);
      R4 = R4 OR R5;
      R4 = PASS R4;
      IF NE JUMP 0xbd9b8d;                   // -> wr_flt_else_19.
      R4 = 0x0;
      DM(0, I3) = R4;
      DM(1, I3) = R4;
      DM(2, I3) = R4;
      DM(3, I3) = R4;
      DM(4, I3) = R4;
      DM(7, I3) = R4;
      JUMP 0xbda195;                         // -> wr_flt_next_2.
.GLOBAL wr_flt_else_19.;
wr_flt_else_19.:
      R4 = 0x2;
      DM(7, I3) = R4;
      R12 = 0x25c5b8;
      R0 = R12 + R10;
      R12 = 0x2;
      R1 = R0 AND R12;
      R12 = -0x4;
      R0 = R0 AND R12;
      I1 = R0;
      R6 = DM(0, I1);
      R1 = PASS R1;
      IF EQ JUMP 0xbd9ba8;                   // -> wr_flt_else_20.
      R6 = LSHIFT R6 BY -16;
.GLOBAL wr_flt_else_20.;
wr_flt_else_20.:
      R12 = 0xffff;
      R6 = R6 AND R12;
      R6 = LSHIFT R6 BY -8;
      R12 = 0x7f;
      R6 = MIN(R6, R12);
      R6 = LSHIFT R6 BY 4;
      R12 = 0x200e0270;
      R6 = R12 + R6;
      I1 = R6;
      R5 = DM(2, I1);
      R11 = PASS R11;
      IF EQ JUMP 0xbd9bcb;                   // -> wr_flt_else_21.
      R4 = DM(14, I3);
      F5 = F5 - F4;
      R12 = 0x3e800000;                 // 0.25
      F5 = F5 * F12;
      F5 = F5 + F4;
.GLOBAL wr_flt_else_21.;
wr_flt_else_21.:
      DM(14, I3) = R5;
      R2 = DM(11, I3);
      F2 = F2 * F5;
      R12 = 0x3f800000;                 // 1.0
      F5 = F2 + F12;
      F15 = PASS F5;
      I12 = 0xbd9bdc;                        // return address - 1: wr_flt_ret_22. - 1
      JUMP 0xbda1a2;                         // -> wr_flt_sub_recip.
.GLOBAL wr_flt_ret_22.;
wr_flt_ret_22.:
      F3 = PASS F15;
      F3 = F3 * F2;
      DM(19, I3) = R3;
      R12 = 0x25c5c2;
      R0 = R12 + R10;
      R12 = 0x2;
      R1 = R0 AND R12;
      R12 = -0x4;
      R0 = R0 AND R12;
      I1 = R0;
      R6 = DM(0, I1);
      R1 = PASS R1;
      IF EQ JUMP 0xbd9bf9;                   // -> wr_flt_else_23.
      R6 = LSHIFT R6 BY -16;
.GLOBAL wr_flt_else_23.;
wr_flt_else_23.:
      R12 = 0xffff;
      R6 = R6 AND R12;
      R6 = LSHIFT R6 BY -8;
      R12 = 0x7f;
      R6 = MIN(R6, R12);
      R6 = LSHIFT R6 BY 4;
      R12 = 0x200e0270;
      R6 = R12 + R6;
      I1 = R6;
      R5 = DM(2, I1);
      R11 = PASS R11;
      IF EQ JUMP 0xbd9c1c;                   // -> wr_flt_else_24.
      R4 = DM(15, I3);
      F5 = F5 - F4;
      R12 = 0x3e800000;                 // 0.25
      F5 = F5 * F12;
      F5 = F5 + F4;
.GLOBAL wr_flt_else_24.;
wr_flt_else_24.:
      DM(15, I3) = R5;
      R2 = DM(12, I3);
      R12 = 0x25c5c6;
      R0 = R12 + R10;
      R12 = 0x2;
      R1 = R0 AND R12;
      R12 = -0x4;
      R0 = R0 AND R12;
      I1 = R0;
      R6 = DM(0, I1);
      R1 = PASS R1;
      IF EQ JUMP 0xbd9c37;                   // -> wr_flt_else_25.
      R6 = LSHIFT R6 BY -16;
.GLOBAL wr_flt_else_25.;
wr_flt_else_25.:
      R12 = 0xffff;
      R6 = R6 AND R12;
      R6 = LSHIFT R6 BY -8;
      R12 = 0x7f;
      R6 = MIN(R6, R12);
      R6 = LSHIFT R6 BY 4;
      R12 = 0x200e0270;
      R6 = R12 + R6;
      I1 = R6;
      R6 = DM(3, I1);
      R11 = PASS R11;
      IF EQ JUMP 0xbd9c5a;                   // -> wr_flt_else_26.
      R4 = DM(17, I3);
      F6 = F6 - F4;
      R12 = 0x3e800000;                 // 0.25
      F6 = F6 * F12;
      F6 = F6 + F4;
.GLOBAL wr_flt_else_26.;
wr_flt_else_26.:
      DM(17, I3) = R6;
      F2 = F2 * F6;
      F3 = F5 + F2;
      F3 = F3 * F5;
      R12 = 0x3f800000;                 // 1.0
      F3 = F3 + F12;
      F15 = PASS F3;
      I12 = 0xbd9c6b;                        // return address - 1: wr_flt_ret_27. - 1
      JUMP 0xbda1a2;                         // -> wr_flt_sub_recip.
.GLOBAL wr_flt_ret_27.;
wr_flt_ret_27.:
      F6 = PASS F15;
      R4 = DM(9, I3);
      F4 = F4 * F2;
      F3 = F5 * F6;
      F5 = F5 + F5;
      DM(20, I3) = R6;
      DM(21, I3) = R3;
      DM(22, I3) = R5;
      DM(23, I3) = R4;
      R12 = 0x25c5ba;
      R0 = R12 + R10;
      R12 = 0x2;
      R1 = R0 AND R12;
      R12 = -0x4;
      R0 = R0 AND R12;
      I1 = R0;
      R6 = DM(0, I1);
      R1 = PASS R1;
      IF EQ JUMP 0xbd9c93;                   // -> wr_flt_else_28.
      R6 = LSHIFT R6 BY -16;
.GLOBAL wr_flt_else_28.;
wr_flt_else_28.:
      R12 = 0xffff;
      R6 = R6 AND R12;
      R6 = LSHIFT R6 BY -8;
      R12 = 0x7f;
      R6 = MIN(R6, R12);
      R6 = LSHIFT R6 BY 4;
      R12 = 0x200e0270;
      R6 = R12 + R6;
      I1 = R6;
      R5 = DM(2, I1);
      R11 = PASS R11;
      IF EQ JUMP 0xbd9cb6;                   // -> wr_flt_else_29.
      R4 = DM(16, I3);
      F5 = F5 - F4;
      R12 = 0x3e800000;                 // 0.25
      F5 = F5 * F12;
      F5 = F5 + F4;
.GLOBAL wr_flt_else_29.;
wr_flt_else_29.:
      DM(16, I3) = R5;
      R2 = DM(13, I3);
      R12 = 0x25c5bc;
      R0 = R12 + R10;
      R12 = 0x2;
      R1 = R0 AND R12;
      R12 = -0x4;
      R0 = R0 AND R12;
      I1 = R0;
      R6 = DM(0, I1);
      R1 = PASS R1;
      IF EQ JUMP 0xbd9cd1;                   // -> wr_flt_else_30.
      R6 = LSHIFT R6 BY -16;
.GLOBAL wr_flt_else_30.;
wr_flt_else_30.:
      R12 = 0xffff;
      R6 = R6 AND R12;
      R6 = LSHIFT R6 BY -8;
      R12 = 0x7f;
      R6 = MIN(R6, R12);
      R6 = LSHIFT R6 BY 4;
      R12 = 0x200e0270;
      R6 = R12 + R6;
      I1 = R6;
      R6 = DM(3, I1);
      R11 = PASS R11;
      IF EQ JUMP 0xbd9cf4;                   // -> wr_flt_else_31.
      R4 = DM(18, I3);
      F6 = F6 - F4;
      R12 = 0x3e800000;                 // 0.25
      F6 = F6 * F12;
      F6 = F6 + F4;
.GLOBAL wr_flt_else_31.;
wr_flt_else_31.:
      DM(18, I3) = R6;
      F2 = F2 * F6;
      F3 = F5 + F2;
      F3 = F3 * F5;
      R12 = 0x3f800000;                 // 1.0
      F3 = F3 + F12;
      F15 = PASS F3;
      I12 = 0xbd9d05;                        // return address - 1: wr_flt_ret_32. - 1
      JUMP 0xbda1a2;                         // -> wr_flt_sub_recip.
.GLOBAL wr_flt_ret_32.;
wr_flt_ret_32.:
      F6 = PASS F15;
      R4 = DM(10, I3);
      F4 = F4 * F2;
      F3 = F5 * F6;
      F5 = F5 + F5;
      DM(24, I3) = R6;
      DM(25, I3) = R3;
      DM(26, I3) = R5;
      DM(27, I3) = R4;
      R0 = DM(0, I3);
      R1 = DM(1, I3);
      R2 = DM(2, I3);
      R3 = DM(3, I3);
      R4 = DM(4, I3);
      DM(6, I3) = R9;
      R9 = DM(19, I3);
      R10 = DM(8, I3);
      R15 = 0xff;
      R12 = -0x40800000;                // -1.0
      R14 = 0x3f800000;                 // 1.0
      R13 = 0x20;
.GLOBAL wr_flt_loop_33.;
wr_flt_loop_33.:
      R5 = DM(I4, M6);
      R6 = LSHIFT R5 BY -23;
      R6 = R6 AND R15;
      COMP(R6, R15);
      IF NE JUMP 0xbd9d3b;                   // -> wr_flt_else_34.
      R5 = 0x0;
.GLOBAL wr_flt_else_34.;
wr_flt_else_34.:
      F6 = F5 - F0;
      F6 = F6 * F9;
      F7 = F0 + F6;
      F0 = F7 + F6;
      F7 = F7 * F10;
      F5 = F5 + F7;
      F6 = F5 - F2, R7 = DM(20, I3);
      F7 = F1 * F7, R8 = DM(21, I3);
      F6 = F6 * F8, R8 = DM(22, I3);
      F6 = F6 + F7, R11 = DM(23, I3);
      F7 = F6 + F6;
      F1 = F7 - F1;
      F8 = F8 * F6;
      F2 = F2 + F8;
      F11 = F11 * F6;
      F5 = F5 + F11;
      F6 = F5 - F4, R7 = DM(24, I3);
      F7 = F3 * F7, R8 = DM(25, I3);
      F6 = F6 * F8, R8 = DM(26, I3);
      F6 = F6 + F7, R11 = DM(27, I3);
      F7 = F6 + F6;
      F3 = F7 - F3;
      F8 = F8 * F6;
      F4 = F4 + F8;
      F11 = F11 * F6;
      F5 = F5 + F11;
      F5 = MAX(F5, F12);
      F5 = MIN(F5, F14);
      DM(I5, M6) = F5;
      R13 = R13 - 1;
      IF NE JUMP 0xbd9d30;                   // -> wr_flt_loop_33.
      DM(0, I3) = R0;
      DM(1, I3) = R1;
      DM(2, I3) = R2;
      DM(3, I3) = R3;
      DM(4, I3) = R4;
      R9 = DM(6, I3);
      JUMP 0xbda195;                         // -> wr_flt_next_2.
.GLOBAL wr_flt_else_4.;
wr_flt_else_4.:
      R12 = 0x6;
      COMP(R4, R12);
      IF EQ JUMP 0xbd9d91;                   // -> wr_flt_else_35.
      R4 = 0x0;
      DM(7, I3) = R4;
      JUMP 0xbda195;                         // -> wr_flt_next_2.
.GLOBAL wr_flt_else_35.;
wr_flt_else_35.:
      R12 = LSHIFT R9 BY 7;
      R13 = LSHIFT R9 BY 4;
      R12 = R12 + R13;
      R13 = LSHIFT R9 BY 1;
      R10 = R12 + R13;
      R5 = DM(7, I3);
      R12 = 0x1;
      COMP(R5, R12);
      IF EQ JUMP 0xbd9dbb;                   // -> wr_flt_else_36.
      R4 = 0x0;
      DM(0, I3) = R4;
      DM(1, I3) = R4;
      DM(2, I3) = R4;
      DM(3, I3) = R4;
      DM(4, I3) = R4;
      DM(5, I3) = R4;
      DM(6, I3) = R4;
      DM(7, I3) = R4;
      R4 = 0x1;
      DM(7, I3) = R4;
.GLOBAL wr_flt_else_36.;
wr_flt_else_36.:
      R0 = LSHIFT R9 BY 2;
      R12 = 0x254a60;
      R0 = R12 + R0;
      I1 = R0;
      R0 = DM(0, I1);
      R0 = PASS R0;
      IF NE JUMP 0xbd9dce;                   // -> wr_flt_else_37.
      JUMP 0xbda195;                         // -> wr_flt_next_2.
.GLOBAL wr_flt_else_37.;
wr_flt_else_37.:
      I4 = R0;
      I5 = R0;
      R4 = DM(4, I3);
      R5 = DM(5, I3);
      R1 = 0x1;
      R1 = LSHIFT R1 BY R9;
      R0 = DM(0x25c4b0);
      R0 = R0 AND R1;
      R0 = PASS R0;
      IF EQ JUMP 0xbd9de4;                   // -> wr_flt_else_38.
      R5 = 0x4;
.GLOBAL wr_flt_else_38.;
wr_flt_else_38.:
      R0 = DM(0x25c4ac);
      R0 = LSHIFT R0 BY -16;
      R0 = R0 AND R1;
      R0 = PASS R0;
      IF EQ JUMP 0xbd9e16;                   // -> wr_flt_else_39.
      R12 = 0x25c5ca;
      R0 = R12 + R10;
      R12 = 0x2;
      R1 = R0 AND R12;
      R12 = -0x4;
      R0 = R0 AND R12;
      I1 = R0;
      R6 = DM(0, I1);
      R1 = PASS R1;
      IF EQ JUMP 0xbd9e06;                   // -> wr_flt_else_40.
      R6 = LSHIFT R6 BY -16;
.GLOBAL wr_flt_else_40.;
wr_flt_else_40.:
      R12 = 0xffff;
      R6 = R6 AND R12;
      R6 = PASS R6;
      IF EQ JUMP 0xbd9e10;                   // -> wr_flt_else_41.
      R4 = 0x0;                         // 0.0
.GLOBAL wr_flt_else_41.;
wr_flt_else_41.:
      R5 = 0x1;
      R6 = 0x0;
      DM(6, I3) = R6;
.GLOBAL wr_flt_else_39.;
wr_flt_else_39.:
      R12 = 0x1;
      COMP(R5, R12);
      IF NE JUMP 0xbd9e7a;                   // -> wr_flt_else_42.
      R12 = 0x25c5c0;
      R0 = R12 + R10;
      R12 = 0x2;
      R1 = R0 AND R12;
      R12 = -0x4;
      R0 = R0 AND R12;
      I1 = R0;
      R6 = DM(0, I1);
      R1 = PASS R1;
      IF EQ JUMP 0xbd9e33;                   // -> wr_flt_else_43.
      R6 = LSHIFT R6 BY -16;
.GLOBAL wr_flt_else_43.;
wr_flt_else_43.:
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
      IF EQ JUMP 0xbd9e66;                   // -> wr_flt_else_44.
      R6 = LSHIFT R6 BY -16;
.GLOBAL wr_flt_else_44.;
wr_flt_else_44.:
      R12 = 0xffff;
      R6 = R6 AND R12;
      R6 = PASS R6;
      IF NE JUMP 0xbd9e71;                   // -> wr_flt_else_45.
      R7 = 0x3f800000;                  // 1.0
.GLOBAL wr_flt_else_45.;
wr_flt_else_45.:
      R12 = 0x3f800000;                 // 1.0
      COMP(F7, F12);
      IF LT JUMP 0xbd9e7a;                   // -> wr_flt_else_46.
      R5 = 0x2;
.GLOBAL wr_flt_else_46.;
wr_flt_else_46.:
.GLOBAL wr_flt_else_42.;
wr_flt_else_42.:
      R12 = 0x2;
      COMP(R5, R12);
      IF NE JUMP 0xbd9ec0;                   // -> wr_flt_else_47.
      R12 = 0x25c5c2;
      R0 = R12 + R10;
      R12 = 0x2;
      R1 = R0 AND R12;
      R12 = -0x4;
      R0 = R0 AND R12;
      I1 = R0;
      R6 = DM(0, I1);
      R1 = PASS R1;
      IF EQ JUMP 0xbd9e97;                   // -> wr_flt_else_48.
      R6 = LSHIFT R6 BY -16;
.GLOBAL wr_flt_else_48.;
wr_flt_else_48.:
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
      IF LT JUMP 0xbd9ebd;                   // -> wr_flt_else_49.
      R5 = 0x3;
.GLOBAL wr_flt_else_49.;
wr_flt_else_49.:
      JUMP 0xbd9f67;                         // -> wr_flt_fi_50.
.GLOBAL wr_flt_else_47.;
wr_flt_else_47.:
      R12 = 0x3;
      COMP(R5, R12);
      IF NE JUMP 0xbd9f28;                   // -> wr_flt_else_51.
      R12 = 0x25c5c4;
      R0 = R12 + R10;
      R12 = 0x2;
      R1 = R0 AND R12;
      R12 = -0x4;
      R0 = R0 AND R12;
      I1 = R0;
      R6 = DM(0, I1);
      R1 = PASS R1;
      IF EQ JUMP 0xbd9edd;                   // -> wr_flt_else_52.
      R6 = LSHIFT R6 BY -16;
.GLOBAL wr_flt_else_52.;
wr_flt_else_52.:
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
      IF EQ JUMP 0xbd9f14;                   // -> wr_flt_else_53.
      R7 = LSHIFT R7 BY -16;
.GLOBAL wr_flt_else_53.;
wr_flt_else_53.:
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
.GLOBAL wr_flt_else_51.;
wr_flt_else_51.:
      R12 = 0x4;
      COMP(R5, R12);
      IF NE JUMP 0xbd9f67;                   // -> wr_flt_else_54.
      R12 = 0x25c5c8;
      R0 = R12 + R10;
      R12 = 0x2;
      R1 = R0 AND R12;
      R12 = -0x4;
      R0 = R0 AND R12;
      I1 = R0;
      R6 = DM(0, I1);
      R1 = PASS R1;
      IF EQ JUMP 0xbd9f45;                   // -> wr_flt_else_55.
      R6 = LSHIFT R6 BY -16;
.GLOBAL wr_flt_else_55.;
wr_flt_else_55.:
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
      IF NE JUMP 0xbd9f67;                   // -> wr_flt_else_56.
      R5 = 0x0;
.GLOBAL wr_flt_else_56.;
wr_flt_else_56.:
.GLOBAL wr_flt_else_54.;
wr_flt_else_54.:
.GLOBAL wr_flt_fi_50.;
wr_flt_fi_50.:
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
      IF EQ JUMP 0xbd9f82;                   // -> wr_flt_else_57.
      R5 = LSHIFT R5 BY -16;
.GLOBAL wr_flt_else_57.;
wr_flt_else_57.:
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
      IF EQ JUMP 0xbd9fb3;                   // -> wr_flt_else_58.
      R5 = LSHIFT R5 BY -16;
.GLOBAL wr_flt_else_58.;
wr_flt_else_58.:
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
      IF EQ JUMP 0xbd9fdc;                   // -> wr_flt_else_59.
      R6 = LSHIFT R6 BY -16;
.GLOBAL wr_flt_else_59.;
wr_flt_else_59.:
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
      IF EQ JUMP 0xbda00c;                   // -> wr_flt_else_60.
      R5 = LSHIFT R5 BY -16;
.GLOBAL wr_flt_else_60.;
wr_flt_else_60.:
      R12 = 0xffff;
      R5 = R5 AND R12;
      R12 = -0x8;
      F5 = FLOAT R5 BY R12;
      R12 = 0x42fe0000;                 // 127.0
      F5 = MIN(F5, F12);
      R12 = 0x42700000;                 // 60.0
      F5 = F5 - F12;
      R12 = 0x3f8a0985;                 // 1.0784155130386353
      F5 = F5 * F12;
      F5 = F5 * F6;
      F4 = F4 + F5;
      R12 = 0x0;                        // 0.0
      F4 = MAX(F4, F12);
      R12 = 0x42fe0000;                 // 127.0
      F4 = MIN(F4, F12);
      R12 = 0x3c010204;                 // 0.007874015718698502
      F4 = F4 * F12;
      R8 = DM(2, I3);
      F4 = F4 - F8;
      R12 = 0x25c5b8;
      R0 = R12 + R10;
      R12 = 0x2;
      R1 = R0 AND R12;
      R12 = -0x4;
      R0 = R0 AND R12;
      I1 = R0;
      R5 = DM(0, I1);
      R1 = PASS R1;
      IF EQ JUMP 0xbda04a;                   // -> wr_flt_else_61.
      R5 = LSHIFT R5 BY -16;
.GLOBAL wr_flt_else_61.;
wr_flt_else_61.:
      R12 = 0xffff;
      R5 = R5 AND R12;
      R12 = -0x8;
      F5 = FLOAT R5 BY R12;
      R12 = 0x42fe0000;                 // 127.0
      F5 = MIN(F5, F12);
      R12 = 0x3f800000;                 // 1.0
      F5 = F5 * F12;
      F5 = F5 * F12;
      R12 = 0x0;
      F5 = MAX(F5, F12);
      R12 = 0x42fdff7d;                 // 126.9990005493164
      F5 = MIN(F5, F12);
      R0 = TRUNC F5;
      R12 = 0x0;
      F1 = FLOAT R0 BY R12;
      F1 = F5 - F1;
      R0 = LSHIFT R0 BY 2;
      R12 = 0x200e0e70;
      R0 = R12 + R0;
      I1 = R0;
      R2 = DM(0, I1);
      R3 = DM(1, I1);
      F3 = F3 - F2;
      F3 = F1 * F3;
      F7 = F2 + F3;
      F5 = PASS F8;
      R12 = 0x3fcccccd;                 // 1.600000023841858
      F5 = F5 * F12;
      R12 = 0x3f400000;                 // 0.75
      F5 = F5 + F12;
      F5 = F5 * F7;
      R12 = 0x3f733333;                 // 0.949999988079071
      F5 = MIN(F5, F12);
      R12 = 0x0;                        // 0.0
      COMP(F4, F12);
      IF LE JUMP 0xbda099;                   // -> wr_flt_else_62.
      R5 = 0x3f0ccccd;                  // 0.550000011920929
.GLOBAL wr_flt_else_62.;
wr_flt_else_62.:
      F11 = F4 * F5;
      F4 = F8 + F11;
      DM(2, I3) = R4;
      R12 = 0x3d000000;                 // 0.03125
      F11 = F11 * F12;
      R12 = 0x42fe0000;                 // 127.0
      F4 = F4 * F12;
      DM(8, I3) = R4;
      R12 = 0x3f800000;                 // 1.0
      F4 = F4 * F12;
      R12 = 0x0;
      F4 = MAX(F4, F12);
      R12 = 0x42fdff7d;                 // 126.9990005493164
      F4 = MIN(F4, F12);
      R0 = TRUNC F4;
      R12 = 0x0;
      F1 = FLOAT R0 BY R12;
      F1 = F4 - F1;
      R0 = LSHIFT R0 BY 2;
      R12 = 0x200e0a70;
      R0 = R12 + R0;
      I1 = R0;
      R2 = DM(0, I1);
      R3 = DM(1, I1);
      F3 = F3 - F2;
      F3 = F1 * F3;
      F6 = F2 + F3;
      R12 = 0x25c5bc;
      R0 = R12 + R10;
      R12 = 0x2;
      R1 = R0 AND R12;
      R12 = -0x4;
      R0 = R0 AND R12;
      I1 = R0;
      R7 = DM(0, I1);
      R1 = PASS R1;
      IF EQ JUMP 0xbda0e8;                   // -> wr_flt_else_63.
      R7 = LSHIFT R7 BY -16;
.GLOBAL wr_flt_else_63.;
wr_flt_else_63.:
      R12 = 0xffff;
      R7 = R7 AND R12;
      R12 = -0x8;
      F7 = FLOAT R7 BY R12;
      R12 = 0x42fe0000;                 // 127.0
      F7 = MIN(F7, F12);
      R12 = 0x3c010204;                 // 0.007874015718698502
      F7 = F7 * F12;
      F7 = F7 * F7;
      F4 = PASS F7;
      R12 = 0x40800000;                 // 4.0
      F4 = F4 * F12;
      R12 = 0x3f000000;                 // 0.5
      F4 = F4 + F12;
      F15 = PASS F4;
      I12 = 0xbda10b;                        // return address - 1: wr_flt_ret_64. - 1
      JUMP 0xbda1a2;                         // -> wr_flt_sub_recip.
.GLOBAL wr_flt_ret_64.;
wr_flt_ret_64.:
      F10 = PASS F15;
      R12 = 0x3f800000;                 // 1.0
      F4 = F12 - F6;
      F15 = PASS F4;
      I12 = 0xbda11a;                        // return address - 1: wr_flt_ret_65. - 1
      JUMP 0xbda1a2;                         // -> wr_flt_sub_recip.
.GLOBAL wr_flt_ret_65.;
wr_flt_ret_65.:
      F2 = PASS F15;
      F2 = F2 * F6;
      F3 = F4 * F4;
      F6 = F6 * F4;
      R12 = 0x40000000;                 // 2.0
      F10 = F10 - F12;
      F10 = F10 * F6;
      R12 = 0x3f800000;                 // 1.0
      F10 = F10 + F12;
      F15 = PASS F10;
      I12 = 0xbda131;                        // return address - 1: wr_flt_ret_66. - 1
      JUMP 0xbda1a2;                         // -> wr_flt_sub_recip.
.GLOBAL wr_flt_ret_66.;
wr_flt_ret_66.:
      F5 = PASS F15;
      F3 = F3 * F5;
      F6 = F6 * F5;
      F14 = F7 * F7;
      R12 = -0x416a09e6;                // -0.2928932309150696
      F14 = F14 * F12;
      R12 = 0x3f800000;                 // 1.0
      F14 = F14 + F12;
      R0 = DM(0, I3);
      R1 = DM(1, I3);
      R7 = 0xff;
      R10 = -0x40851eb8;                // -0.9800000190734863
      R15 = 0x3f7ae148;                 // 0.9800000190734863
      R13 = 0x20;
.GLOBAL wr_flt_loop_67.;
wr_flt_loop_67.:
      F8 = F8 + F11, R4 = DM(I4, M6);
      R5 = LSHIFT R4 BY -23;
      R5 = R5 AND R7;
      COMP(R5, R7);
      IF NE JUMP 0xbda15b;                   // -> wr_flt_else_68.
      R4 = 0x0;
.GLOBAL wr_flt_else_68.;
wr_flt_else_68.:
      F4 = F4 - F1;
      F4 = F4 * F6;
      F5 = F0 * F3;
      F4 = F4 + F5;
      F5 = F4 - F0;
      F0 = F4 + F5;
      F5 = F2 * F4;
      F4 = F1 + F5;
      F1 = F4 + F5;
      F4 = F4 * F8;
      F4 = F4 * F14;
      F4 = MAX(F4, F10);
      F4 = MIN(F4, F15);
      DM(I5, M6) = F4;
      R13 = R13 - 1;
      IF NE JUMP 0xbda14e;                   // -> wr_flt_loop_67.
      DM(0, I3) = R0;
      DM(1, I3) = R1;
      R0 = LSHIFT R1 BY -23;
      R12 = 0xff;
      R0 = R0 AND R12;
      COMP(R0, R12);
      IF NE JUMP 0xbda195;                   // -> wr_flt_else_69.
      R4 = 0x0;
      DM(0, I3) = R4;
      DM(1, I3) = R4;
      DM(2, I3) = R4;
      DM(3, I3) = R4;
      DM(4, I3) = R4;
      DM(5, I3) = R4;
      DM(6, I3) = R4;
      DM(7, I3) = R4;
.GLOBAL wr_flt_else_69.;
wr_flt_else_69.:
.GLOBAL wr_flt_next_2.;
wr_flt_next_2.:
      R12 = 0x1;
      R9 = R12 + R9;
      R12 = 0x10;
      COMP(R9, R12);
      IF LT JUMP 0xbd9a02;                   // -> wr_flt_track_1.
      JUMP 0xbea400;
.GLOBAL wr_flt_sub_recip.;
wr_flt_sub_recip.:
      R12 = 0x7ef311c7;
      R14 = R12 - R15;
      F13 = F15 * F14;
      R12 = 0x40000000;                 // 2.0
      F13 = F12 - F13;
      F14 = F14 * F13;
      F13 = F15 * F14;
      F13 = F12 - F13;
      F14 = F14 * F13;
      F13 = F15 * F14;
      F13 = F12 - F13;
      F14 = F14 * F13;
      F15 = PASS F14;
      JUMP (M14, I12);
.wr_filter..end:
      .type wr_filter.,STT_FUNC;
