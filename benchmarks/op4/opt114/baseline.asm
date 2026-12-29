.SECTION/PM seg_pmco;
.GLOBAL twin.;
twin.:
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
      DM(0x200bc800) = R4;
      R4 = DM(5, I3);
      R4 = LSHIFT R4 BY R11;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -8;
      DM(0x200bc804) = R4;
      R4 = DM(6, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -8;
      DM(0x200bc808) = R4;
      R4 = DM(7, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -8;
      DM(0x200bc80c) = R4;
      R4 = DM(8, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      DM(0x200bc810) = R4;
      R4 = DM(8, I3);
      R4 = LSHIFT R4 BY R11;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -8;
      DM(0x200bc814) = R4;
      R4 = DM(9, I1);
      R4 = LSHIFT R4 BY R8;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -8;
      DM(0x200bc818) = R4;
      R4 = DM(9, I3);
      R4 = LSHIFT R4 BY R11;
      R4 = R4 AND R7;
      R12 = 0x7f00;
      R4 = MIN(R4, R12);
      R4 = LSHIFT R4 BY -8;
      DM(0x200bc81c) = R4;
      R0 = DM(0x2dde9c);
      I2 = R0;
      R0 = DM(0, I2);                   // on
      R12 = 0xd;
      COMP(R0, R12);
      IF EQ JUMP 0xbdc0bb;                   // -> wr_twin_else_1.
      R0 = 0x0;
      DM(14, I2) = R0;
      DM(18, I2) = R0;
      DM(0, I2) = R12;                  // on
.GLOBAL wr_twin_else_1.;
wr_twin_else_1.:
      R0 = DM(0x2dde98);
      R0 = PASS R0;
      IF EQ JUMP 0xbdc13b;                   // -> wr_twin_else_2.
      R0 = 0x0;
      DM(15, I2) = R0;
      DM(16, I2) = R0;
      DM(19, I2) = R0;
      DM(20, I2) = R0;
      DM(25, I2) = R0;
      R8 = DM(0x200bc804);
      DM(17, I2) = R8;
      R12 = 0x40;
      R9 = R8 - R12;
      R9 = PASS R9;
      IF GE JUMP 0xbdc0df;                   // -> wr_twin_else_3.
      R12 = 0x3f;
      R9 = R12 - R8;
.GLOBAL wr_twin_else_3.;
wr_twin_else_3.:
      R8 = LSHIFT R9 BY 2;
      R12 = 0x200bc100;
      R8 = R8 + R12;
      I1 = R8;
      R8 = DM(0, I1);
      DM(14, I2) = R8;
      R8 = LSHIFT R9 BY 2;
      R12 = 0x200bc200;
      R8 = R8 + R12;
      I1 = R8;
      R8 = DM(0, I1);
      DM(26, I2) = R8;
      R9 = LSHIFT R9 BY 20;
      R12 = -0x7a000000;
      R9 = R9 + R12;
      DM(23, I2) = R9;
      R8 = DM(0x200bc814);
      DM(21, I2) = R8;
      R12 = 0x40;
      R9 = R8 - R12;
      R9 = PASS R9;
      IF GE JUMP 0xbdc113;                   // -> wr_twin_else_4.
      R12 = 0x3f;
      R9 = R12 - R8;
.GLOBAL wr_twin_else_4.;
wr_twin_else_4.:
      R8 = LSHIFT R9 BY 2;
      R12 = 0x200bc100;
      R8 = R8 + R12;
      I1 = R8;
      R8 = DM(0, I1);
      DM(18, I2) = R8;
      R8 = LSHIFT R9 BY 2;
      R12 = 0x200bc200;
      R8 = R8 + R12;
      I1 = R8;
      R8 = DM(0, I1);
      DM(27, I2) = R8;
      R9 = LSHIFT R9 BY 20;
      R12 = -0x7a000000;
      R9 = R9 + R12;
      DM(24, I2) = R9;
      R0 = 0x3f800000;                  // 1.0
      DM(22, I2) = R0;
.GLOBAL wr_twin_else_2.;
wr_twin_else_2.:
      R0 = DM(0x2ddfa8);
      I4 = R0;
      R6 = DM(14, I2);
      R8 = DM(15, I2);
      COMP(R8, R6);
      IF GE JUMP 0xbdc234;                   // -> wr_twin_silent_5.
      R0 = DM(23, I2);
      R12 = -0x7a000000;
      R0 = R0 - R12;
      R0 = LSHIFT R0 BY -18;
      R12 = 0x200bc200;
      R0 = R12 + R0;
      I1 = R0;
      R1 = DM(0, I1);
      R0 = DM(26, I2);
      COMP(R0, R1);
      IF NE JUMP 0xbdc234;                   // -> wr_twin_silent_5.
      R4 = DM(0x200bc800);
      R12 = -0x8;
      F4 = FLOAT R4 BY R12;
      R12 = DM(0x2ddfd0);
      F4 = F4 + F12;
      R12 = 0x42f80000;                 // 124.0
      F4 = F4 - F12;
      R12 = 0x3daaaaab;                 // 0.0833333358168602
      F4 = F4 * F12;
      R12 = 0x40a00000;                 // 5.0
      F4 = MIN(F4, F12);
      F15 = PASS F4;
      I12 = 0xbdc17f;                        // return address - 1: wr_twin_ret_7. - 1
      JUMP 0xbdc318;                         // -> wr_twin_sub_exp2.
.GLOBAL wr_twin_ret_7.;
wr_twin_ret_7.:
      F10 = PASS F15;
      R5 = DM(0x200bc818);
      R12 = 0x7f;
      R5 = R12 - R5;
      R12 = 0x0;
      F5 = FLOAT R5 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F5 = F5 * F12;
      R8 = DM(0x200bc808);
      R8 = LSHIFT R8 BY 2;
      R12 = 0x200bb200;
      R8 = R8 + R12;
      I1 = R8;
      R14 = DM(0, I1);
      R8 = DM(0x200bc80c);
      R8 = LSHIFT R8 BY 2;
      R12 = 0x200bb000;
      R8 = R8 + R12;
      I1 = R8;
      R15 = DM(0, I1);
      R4 = DM(25, I2);
      R13 = DM(22, I2);
      R0 = DM(0x200bc808);
      R12 = 0x40;
      R0 = R0 - R12;
      DM(0x200bc828) = R0;
      R11 = DM(23, I2);
      R8 = DM(15, I2);
      R9 = DM(16, I2);
      R3 = DM(17, I2);
      R3 = R3 - R12;
      R7 = 0x20;
.GLOBAL wr_twin_loop_10.;
wr_twin_loop_10.:
      R0 = PASS R8;
      R1 = PASS R8;
      R1 = R1 + 1;
      COMP(R1, R6);
      IF LT JUMP 0xbdc1cd;                   // -> wr_twin_else_11.
      R1 = PASS R8;
.GLOBAL wr_twin_else_11.;
wr_twin_else_11.:
      R3 = PASS R3;
      IF GE JUMP 0xbdc1d9;                   // -> wr_twin_else_12.
      R12 = 0x1;
      R2 = R6 - R12;
      R0 = R2 - R0;
      R1 = R2 - R1;
.GLOBAL wr_twin_else_12.;
wr_twin_else_12.:
      R0 = LSHIFT R0 BY 2;
      R0 = R11 + R0;
      I1 = R0;
      R0 = DM(0, I1);
      R1 = LSHIFT R1 BY 2;
      R1 = R11 + R1;
      I1 = R1;
      R1 = DM(0, I1);
      F1 = F1 - F0;
      F1 = F1 * F9;
      F0 = F0 + F1;
      F1 = F0 - F4;
      F1 = F1 * F14;
      F4 = F4 + F1;
      R2 = DM(0x200bc828);
      R2 = PASS R2;
      IF LE JUMP 0xbdc1fd;                   // -> wr_twin_else_13.
      F0 = F0 - F4;
      JUMP 0xbdc203;                         // -> wr_twin_fi_14.
.GLOBAL wr_twin_else_13.;
wr_twin_else_13.:
      R2 = PASS R2;
      IF GE JUMP 0xbdc203;                   // -> wr_twin_else_15.
      F0 = PASS F4;
.GLOBAL wr_twin_else_15.;
wr_twin_else_15.:
.GLOBAL wr_twin_fi_14.;
wr_twin_fi_14.:
      F0 = F0 * F13;
      F13 = F13 * F15;
      F0 = F0 * F5;
      DM(I4, M6) = F0;
      F9 = F9 + F10;
      R0 = TRUNC F9;
      R8 = R8 + R0;
      R12 = 0x0;
      F0 = FLOAT R0 BY R12;
      F9 = F9 - F0;
      COMP(R8, R6);
      IF GE JUMP 0xbdc21b;                   // -> wr_twin_tail_8.
      R7 = R7 - 1;
      IF NE JUMP 0xbdc1c5;                   // -> wr_twin_loop_10.
      JUMP 0xbdc229;                         // -> wr_twin_save_9.
.GLOBAL wr_twin_tail_8.;
wr_twin_tail_8.:
      R12 = 0x1;
      R7 = R7 - R12;
      R0 = 0x0;
      R7 = PASS R7;
      IF LE JUMP 0xbdc229;                   // -> wr_twin_else_16.
.GLOBAL wr_twin_loop_17.;
wr_twin_loop_17.:
      DM(I4, M6) = F0;
      R7 = R7 - 1;
      IF NE JUMP 0xbdc224;                   // -> wr_twin_loop_17.
.GLOBAL wr_twin_else_16.;
wr_twin_else_16.:
.GLOBAL wr_twin_save_9.;
wr_twin_save_9.:
      DM(15, I2) = R8;
      DM(16, I2) = R9;
      DM(25, I2) = R4;
      DM(22, I2) = R13;
      JUMP 0xbdc23d;                         // -> wr_twin_end_6.
.GLOBAL wr_twin_silent_5.;
wr_twin_silent_5.:
      R0 = 0x0;
      R7 = 0x20;
.GLOBAL wr_twin_loop_18.;
wr_twin_loop_18.:
      DM(I4, M6) = F0;
      R7 = R7 - 1;
      IF NE JUMP 0xbdc238;                   // -> wr_twin_loop_18.
.GLOBAL wr_twin_end_6.;
wr_twin_end_6.:
      R0 = DM(0x2ddfa8);
      I4 = R0;
      R6 = DM(18, I2);
      R8 = DM(19, I2);
      COMP(R8, R6);
      IF GE JUMP 0xbdc315;                   // -> wr_twin_silent_19.
      R0 = DM(24, I2);
      R12 = -0x7a000000;
      R0 = R0 - R12;
      R0 = LSHIFT R0 BY -18;
      R12 = 0x200bc200;
      R0 = R12 + R0;
      I1 = R0;
      R1 = DM(0, I1);
      R0 = DM(27, I2);
      COMP(R0, R1);
      IF NE JUMP 0xbdc315;                   // -> wr_twin_silent_19.
      R4 = DM(0x200bc810);
      R12 = -0x8;
      F4 = FLOAT R4 BY R12;
      R12 = DM(0x2ddfd0);
      F4 = F4 + F12;
      R12 = 0x42f80000;                 // 124.0
      F4 = F4 - F12;
      R12 = 0x3daaaaab;                 // 0.0833333358168602
      F4 = F4 * F12;
      R12 = 0x40a00000;                 // 5.0
      F4 = MIN(F4, F12);
      F15 = PASS F4;
      I12 = 0xbdc281;                        // return address - 1: wr_twin_ret_21. - 1
      JUMP 0xbdc318;                         // -> wr_twin_sub_exp2.
.GLOBAL wr_twin_ret_21.;
wr_twin_ret_21.:
      F10 = PASS F15;
      R5 = DM(0x200bc818);
      R12 = 0x0;
      F5 = FLOAT R5 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F5 = F5 * F12;
      R14 = DM(0x200bc81c);
      R12 = 0x40;
      R14 = R14 - R12;
      R12 = 0x20;
      COMP(R6, R12);
      IF GT JUMP 0xbdc2ab;                   // -> wr_twin_else_22.
      R14 = PASS R14;
      IF LT JUMP 0xbdc2ab;                   // -> wr_twin_else_23.
      R12 = 0x0;
      F15 = FLOAT R6 BY R12;
.GLOBAL wr_twin_wrap_24.;
wr_twin_wrap_24.:
      COMP(F10, F15);
      IF LT JUMP 0xbdc2ab;                   // -> wr_twin_else_25.
      F10 = F10 - F15;
      JUMP 0xbdc2a3;                         // -> wr_twin_wrap_24.
.GLOBAL wr_twin_else_25.;
wr_twin_else_25.:
.GLOBAL wr_twin_else_23.;
wr_twin_else_23.:
.GLOBAL wr_twin_else_22.;
wr_twin_else_22.:
      R11 = DM(24, I2);
      R8 = DM(19, I2);
      R9 = DM(20, I2);
      R3 = DM(21, I2);
      R12 = 0x40;
      R3 = R3 - R12;
      R7 = 0x20;
.GLOBAL wr_twin_loop_28.;
wr_twin_loop_28.:
      R0 = PASS R8;
      R1 = PASS R8;
      R1 = R1 + 1;
      COMP(R1, R6);
      IF LT JUMP 0xbdc2c9;                   // -> wr_twin_else_29.
      R14 = PASS R14;
      IF LT JUMP 0xbdc2c8;                   // -> wr_twin_else_30.
      R1 = 0x0;
      JUMP 0xbdc2c9;                         // -> wr_twin_fi_31.
.GLOBAL wr_twin_else_30.;
wr_twin_else_30.:
      R1 = PASS R8;
.GLOBAL wr_twin_fi_31.;
wr_twin_fi_31.:
.GLOBAL wr_twin_else_29.;
wr_twin_else_29.:
      R3 = PASS R3;
      IF GE JUMP 0xbdc2d5;                   // -> wr_twin_else_32.
      R12 = 0x1;
      R2 = R6 - R12;
      R0 = R2 - R0;
      R1 = R2 - R1;
.GLOBAL wr_twin_else_32.;
wr_twin_else_32.:
      R0 = LSHIFT R0 BY 2;
      R0 = R11 + R0;
      I1 = R0;
      R0 = DM(0, I1);
      R1 = LSHIFT R1 BY 2;
      R1 = R11 + R1;
      I1 = R1;
      R1 = DM(0, I1);
      F1 = F1 - F0;
      F1 = F1 * F9;
      F0 = F0 + F1;
      F0 = F0 * F5;
      R1 = DM(0, I4);
      F0 = F0 + F1;
      DM(I4, M6) = F0;
      F9 = F9 + F10;
      R0 = TRUNC F9;
      R8 = R8 + R0;
      R12 = 0x0;
      F0 = FLOAT R0 BY R12;
      F9 = F9 - F0;
      COMP(R8, R6);
      IF LT JUMP 0xbdc307;                   // -> wr_twin_else_33.
      R14 = PASS R14;
      IF LT JUMP 0xbdc304;                   // -> wr_twin_else_34.
      R8 = R8 - R6;
      JUMP 0xbdc307;                         // -> wr_twin_fi_35.
.GLOBAL wr_twin_else_34.;
wr_twin_else_34.:
      JUMP 0xbdc30e;                         // -> wr_twin_tail_26.
.GLOBAL wr_twin_fi_35.;
wr_twin_fi_35.:
.GLOBAL wr_twin_else_33.;
wr_twin_else_33.:
      R7 = R7 - 1;
      IF NE JUMP 0xbdc2b8;                   // -> wr_twin_loop_28.
      JUMP 0xbdc30e;                         // -> wr_twin_save_27.
.GLOBAL wr_twin_tail_26.;
wr_twin_tail_26.:
.GLOBAL wr_twin_save_27.;
wr_twin_save_27.:
      DM(19, I2) = R8;
      DM(20, I2) = R9;
      JUMP 0xbdc315;                         // -> wr_twin_end_20.
.GLOBAL wr_twin_silent_19.;
wr_twin_silent_19.:
.GLOBAL wr_twin_end_20.;
wr_twin_end_20.:
      JUMP 0xbe12bf;                    // synth output
.GLOBAL wr_twin_sub_exp2.;
wr_twin_sub_exp2.:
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
.twin..end:
      .type twin.,STT_FUNC;
