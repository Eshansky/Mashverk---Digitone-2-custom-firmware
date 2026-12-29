.SECTION/PM seg_pmco;
.GLOBAL wr_a.;
wr_a.:
      R0 = DM(0x2ddfa8);
      I4 = R0;
      R0 = I3;
      R12 = 0x60;
      R0 = R12 + R0;
      I3 = R0;
      R9 = 0x0;
      R0 = DM(0x2e5590);
      R9 = R9 OR R0;
      R0 = DM(0x2e5510);
      R1 = DM(0, I3);
      R0 = R0 - R1;
      R9 = R9 OR R0;
      R0 = DM(0x2e5594);
      R9 = R9 OR R0;
      R0 = DM(0x2e5538);
      R1 = DM(1, I3);
      R0 = R0 - R1;
      R9 = R9 OR R0;
      R0 = DM(0x2e5598);
      R9 = R9 OR R0;
      R0 = DM(0x2e5560);
      R1 = DM(2, I3);
      R0 = R0 - R1;
      R9 = R9 OR R0;
      R0 = DM(0x2e559c);
      R9 = R9 OR R0;
      R0 = DM(0x2e5588);
      R1 = DM(3, I3);
      R0 = R0 - R1;
      R9 = R9 OR R0;
      R11 = DM(0x2e54a4);
      R13 = DM(7, I3);
      R15 = 0x3f800000;                 // 1.0
      R9 = PASS R9;
      IF NE JUMP 0xbe7c55;                   // -> wr_test122_else_1.
      R8 = 0x0;
      R0 = DM(0x2e5400);
      R0 = PASS R0;
      IF NE JUMP 0xbe7954;                   // -> wr_test122_else_2.
      R9 = 0x20;
.GLOBAL wr_test122_loop_3.;
wr_test122_loop_3.:
      R2 = DM(-6, I3);
      R6 = DM(0x2e5568);
      F6 = F2 + F6;
      COMP(F6, F15);
      IF GE F6 = F6 - F15;
      DM(-6, I3) = R6;
      R14 = DM(0x2e5580);
      R14 = PASS R14;
      IF NE JUMP 0xbe76c0;                   // -> wr_test122_else_4.
      R5 = DM(-5, I3);
      DM(-4, I3) = R5;
      R4 = 0x0;                         // 0.0
      JUMP 0xbe76fc;                         // -> wr_test122_fi_5.
.GLOBAL wr_test122_else_4.;
wr_test122_else_4.:
      R4 = 0x0;                         // 0.0
      R5 = DM(-5, I3);
      R6 = DM(-4, I3);
      DM(-4, I3) = R5;
      F5 = F5 + F6, R6 = DM(7, I5);
      F5 = F5 * F6;
      F4 = F4 + F5;
      F4 = F4 + F2;
      R0 = TRUNC F4;
      F1 = FLOAT R0 BY R8;
      COMP(F4, F1);
      IF GE JUMP 0xbe76d7;                   // -> wr_test122_else_6.
      F1 = F1 - F15;
.GLOBAL wr_test122_else_6.;
wr_test122_else_6.:
      F4 = F4 - F1;
      R12 = 0x43800000;                 // 256.0
      F4 = F4 * F12;
      F4 = MAX(F4, F8);
      R12 = 0x437fffbe;                 // 255.99899291992188
      F4 = MIN(F4, F12);
      R0 = TRUNC F4;
      F1 = FLOAT R0 BY R8;
      F1 = F4 - F1;
      R0 = LSHIFT R0 BY 2;
      R12 = 0x2e4b00;
      R0 = R12 + R0;
      I1 = R0;
      R2 = DM(0, I1);
      R3 = DM(1, I1);
      F3 = F3 - F2;
      F3 = F1 * F3;
      F4 = F2 + F3;
.GLOBAL wr_test122_fi_5.;
wr_test122_fi_5.:
      R7 = DM(0x2e55d4);
      COMP(R7, R15), R5 = DM(23, I3);
      DM(23, I3) = R4;
      IF EQ JUMP 0xbe7712;                   // -> wr_test122_flat_7.
      F4 = F4 * F7, R7 = DM(28, I5);
      F5 = F5 * F7, R6 = DM(27, I3);
      F4 = F4 + F5, R7 = DM(29, I5);
      F6 = F6 * F7;
      F4 = F4 + F6;
.GLOBAL wr_test122_flat_7.;
wr_test122_flat_7.:
      DM(27, I3) = R4;
      R0 = DM(-2, I3);
      R0 = PASS R0, R5 = DM(-3, I3);
      IF NE JUMP 0xbe7738;                   // -> wr_test122_dec_8.
      R0 = DM(-1, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbe7728;                   // -> wr_test122_else_10.
      R0 = R0 - 1;
      DM(-1, I3) = R0;
      JUMP 0xbe7735;                         // -> wr_test122_fi_11.
.GLOBAL wr_test122_else_10.;
wr_test122_else_10.:
      R6 = DM(0x2e556c);
      F5 = F5 + F6;
      COMP(F5, F15);
      IF LT JUMP 0xbe7735;                   // -> wr_test122_else_12.
      R5 = 0x3f800000;                  // 1.0
      DM(-2, I3) = R5;
.GLOBAL wr_test122_else_12.;
wr_test122_else_12.:
.GLOBAL wr_test122_fi_11.;
wr_test122_fi_11.:
      JUMP 0xbe7744;                         // -> wr_test122_ad_9.
.GLOBAL wr_test122_dec_8.;
wr_test122_dec_8.:
      R6 = DM(0x2e557c);
      F6 = F6 - F5, R7 = DM(2, I5);
      F6 = F6 * F7;
      F5 = F5 + F6, R6 = DM(4, I5);
      F5 = MAX(F5, F6);
.GLOBAL wr_test122_ad_9.;
wr_test122_ad_9.:
      DM(-3, I3) = R5;
      F5 = F5 * F14;
      F4 = F4 * F5;
      DM(-5, I3) = R4;
      R2 = DM(-12, I3);
      R6 = DM(0x2e5540);
      F6 = F2 + F6;
      COMP(F6, F15);
      IF GE F6 = F6 - F15;
      DM(-12, I3) = R6;
      R14 = DM(0x2e5558);
      R14 = PASS R14;
      IF NE JUMP 0xbe7767;                   // -> wr_test122_else_13.
      R5 = DM(-11, I3);
      DM(-10, I3) = R5;
      R4 = 0x0;                         // 0.0
      JUMP 0xbe77a2;                         // -> wr_test122_fi_14.
.GLOBAL wr_test122_else_13.;
wr_test122_else_13.:
      F4 = F4 * F11, R5 = DM(-11, I3);
      R6 = DM(-10, I3);
      DM(-10, I3) = R5;
      F5 = F5 + F6, R6 = DM(-3, I5);
      F5 = F5 * F6;
      F4 = F4 + F5;
      F4 = F4 + F2;
      R0 = TRUNC F4;
      F1 = FLOAT R0 BY R8;
      COMP(F4, F1);
      IF GE JUMP 0xbe777d;                   // -> wr_test122_else_15.
      F1 = F1 - F15;
.GLOBAL wr_test122_else_15.;
wr_test122_else_15.:
      F4 = F4 - F1;
      R12 = 0x43800000;                 // 256.0
      F4 = F4 * F12;
      F4 = MAX(F4, F8);
      R12 = 0x437fffbe;                 // 255.99899291992188
      F4 = MIN(F4, F12);
      R0 = TRUNC F4;
      F1 = FLOAT R0 BY R8;
      F1 = F4 - F1;
      R0 = LSHIFT R0 BY 2;
      R12 = 0x2e4b00;
      R0 = R12 + R0;
      I1 = R0;
      R2 = DM(0, I1);
      R3 = DM(1, I1);
      F3 = F3 - F2;
      F3 = F1 * F3;
      F4 = F2 + F3;
.GLOBAL wr_test122_fi_14.;
wr_test122_fi_14.:
      R7 = DM(0x2e55c8);
      COMP(R7, R15), R5 = DM(22, I3);
      DM(22, I3) = R4;
      IF EQ JUMP 0xbe77b8;                   // -> wr_test122_flat_16.
      F4 = F4 * F7, R7 = DM(25, I5);
      F5 = F5 * F7, R6 = DM(26, I3);
      F4 = F4 + F5, R7 = DM(26, I5);
      F6 = F6 * F7;
      F4 = F4 + F6;
.GLOBAL wr_test122_flat_16.;
wr_test122_flat_16.:
      DM(26, I3) = R4;
      R0 = DM(-8, I3);
      R0 = PASS R0, R5 = DM(-9, I3);
      IF NE JUMP 0xbe77de;                   // -> wr_test122_dec_17.
      R0 = DM(-7, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbe77ce;                   // -> wr_test122_else_19.
      R0 = R0 - 1;
      DM(-7, I3) = R0;
      JUMP 0xbe77db;                         // -> wr_test122_fi_20.
.GLOBAL wr_test122_else_19.;
wr_test122_else_19.:
      R6 = DM(0x2e5544);
      F5 = F5 + F6;
      COMP(F5, F15);
      IF LT JUMP 0xbe77db;                   // -> wr_test122_else_21.
      R5 = 0x3f800000;                  // 1.0
      DM(-8, I3) = R5;
.GLOBAL wr_test122_else_21.;
wr_test122_else_21.:
.GLOBAL wr_test122_fi_20.;
wr_test122_fi_20.:
      JUMP 0xbe77ea;                         // -> wr_test122_ad_18.
.GLOBAL wr_test122_dec_17.;
wr_test122_dec_17.:
      R6 = DM(0x2e5554);
      F6 = F6 - F5, R7 = DM(-8, I5);
      F6 = F6 * F7;
      F5 = F5 + F6, R6 = DM(-6, I5);
      F5 = MAX(F5, F6);
.GLOBAL wr_test122_ad_18.;
wr_test122_ad_18.:
      DM(-9, I3) = R5;
      F5 = F5 * F14;
      F4 = F4 * F5;
      DM(-11, I3) = R4;
      R2 = DM(-18, I3);
      R6 = DM(0x2e5518);
      F6 = F2 + F6;
      COMP(F6, F15);
      IF GE F6 = F6 - F15;
      DM(-18, I3) = R6;
      R14 = DM(0x2e5530);
      R14 = PASS R14;
      IF NE JUMP 0xbe780d;                   // -> wr_test122_else_22.
      R5 = DM(-17, I3);
      DM(-16, I3) = R5;
      R4 = 0x0;                         // 0.0
      JUMP 0xbe7848;                         // -> wr_test122_fi_23.
.GLOBAL wr_test122_else_22.;
wr_test122_else_22.:
      F4 = F4 * F11, R5 = DM(-17, I3);
      R6 = DM(-16, I3);
      DM(-16, I3) = R5;
      F5 = F5 + F6, R6 = DM(-13, I5);
      F5 = F5 * F6;
      F4 = F4 + F5;
      F4 = F4 + F2;
      R0 = TRUNC F4;
      F1 = FLOAT R0 BY R8;
      COMP(F4, F1);
      IF GE JUMP 0xbe7823;                   // -> wr_test122_else_24.
      F1 = F1 - F15;
.GLOBAL wr_test122_else_24.;
wr_test122_else_24.:
      F4 = F4 - F1;
      R12 = 0x43800000;                 // 256.0
      F4 = F4 * F12;
      F4 = MAX(F4, F8);
      R12 = 0x437fffbe;                 // 255.99899291992188
      F4 = MIN(F4, F12);
      R0 = TRUNC F4;
      F1 = FLOAT R0 BY R8;
      F1 = F4 - F1;
      R0 = LSHIFT R0 BY 2;
      R12 = 0x2e4b00;
      R0 = R12 + R0;
      I1 = R0;
      R2 = DM(0, I1);
      R3 = DM(1, I1);
      F3 = F3 - F2;
      F3 = F1 * F3;
      F4 = F2 + F3;
.GLOBAL wr_test122_fi_23.;
wr_test122_fi_23.:
      R7 = DM(0x2e55bc);
      COMP(R7, R15), R5 = DM(21, I3);
      DM(21, I3) = R4;
      IF EQ JUMP 0xbe785e;                   // -> wr_test122_flat_25.
      F4 = F4 * F7, R7 = DM(22, I5);
      F5 = F5 * F7, R6 = DM(25, I3);
      F4 = F4 + F5, R7 = DM(23, I5);
      F6 = F6 * F7;
      F4 = F4 + F6;
.GLOBAL wr_test122_flat_25.;
wr_test122_flat_25.:
      DM(25, I3) = R4;
      R0 = DM(-14, I3);
      R0 = PASS R0, R5 = DM(-15, I3);
      IF NE JUMP 0xbe7884;                   // -> wr_test122_dec_26.
      R0 = DM(-13, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbe7874;                   // -> wr_test122_else_28.
      R0 = R0 - 1;
      DM(-13, I3) = R0;
      JUMP 0xbe7881;                         // -> wr_test122_fi_29.
.GLOBAL wr_test122_else_28.;
wr_test122_else_28.:
      R6 = DM(0x2e551c);
      F5 = F5 + F6;
      COMP(F5, F15);
      IF LT JUMP 0xbe7881;                   // -> wr_test122_else_30.
      R5 = 0x3f800000;                  // 1.0
      DM(-14, I3) = R5;
.GLOBAL wr_test122_else_30.;
wr_test122_else_30.:
.GLOBAL wr_test122_fi_29.;
wr_test122_fi_29.:
      JUMP 0xbe7890;                         // -> wr_test122_ad_27.
.GLOBAL wr_test122_dec_26.;
wr_test122_dec_26.:
      R6 = DM(0x2e552c);
      F6 = F6 - F5, R7 = DM(-18, I5);
      F6 = F6 * F7;
      F5 = F5 + F6, R6 = DM(-16, I5);
      F5 = MAX(F5, F6);
.GLOBAL wr_test122_ad_27.;
wr_test122_ad_27.:
      DM(-15, I3) = R5;
      F5 = F5 * F14;
      F4 = F4 * F5;
      DM(-17, I3) = R4;
      R2 = DM(-24, I3);
      R6 = DM(0x2e54f0);
      F6 = F2 + F6;
      COMP(F6, F15);
      IF GE F6 = F6 - F15;
      DM(-24, I3) = R6;
      R14 = DM(0x2e5508);
      R14 = PASS R14;
      IF NE JUMP 0xbe78b3;                   // -> wr_test122_else_31.
      R5 = DM(-23, I3);
      DM(-22, I3) = R5;
      R4 = 0x0;                         // 0.0
      JUMP 0xbe78ee;                         // -> wr_test122_fi_32.
.GLOBAL wr_test122_else_31.;
wr_test122_else_31.:
      F4 = F4 * F11, R5 = DM(-23, I3);
      R6 = DM(-22, I3);
      DM(-22, I3) = R5;
      F5 = F5 + F6, R6 = DM(-23, I5);
      F5 = F5 * F6;
      F4 = F4 + F5;
      F4 = F4 + F2;
      R0 = TRUNC F4;
      F1 = FLOAT R0 BY R8;
      COMP(F4, F1);
      IF GE JUMP 0xbe78c9;                   // -> wr_test122_else_33.
      F1 = F1 - F15;
.GLOBAL wr_test122_else_33.;
wr_test122_else_33.:
      F4 = F4 - F1;
      R12 = 0x43800000;                 // 256.0
      F4 = F4 * F12;
      F4 = MAX(F4, F8);
      R12 = 0x437fffbe;                 // 255.99899291992188
      F4 = MIN(F4, F12);
      R0 = TRUNC F4;
      F1 = FLOAT R0 BY R8;
      F1 = F4 - F1;
      R0 = LSHIFT R0 BY 2;
      R12 = 0x2e4b00;
      R0 = R12 + R0;
      I1 = R0;
      R2 = DM(0, I1);
      R3 = DM(1, I1);
      F3 = F3 - F2;
      F3 = F1 * F3;
      F4 = F2 + F3;
.GLOBAL wr_test122_fi_32.;
wr_test122_fi_32.:
      R7 = DM(0x2e55b0);
      COMP(R7, R15), R5 = DM(20, I3);
      DM(20, I3) = R4;
      IF EQ JUMP 0xbe7904;                   // -> wr_test122_flat_34.
      F4 = F4 * F7, R7 = DM(19, I5);
      F5 = F5 * F7, R6 = DM(24, I3);
      F4 = F4 + F5, R7 = DM(20, I5);
      F6 = F6 * F7;
      F4 = F4 + F6;
.GLOBAL wr_test122_flat_34.;
wr_test122_flat_34.:
      DM(24, I3) = R4;
      R0 = DM(-20, I3);
      R0 = PASS R0, R5 = DM(-21, I3);
      IF NE JUMP 0xbe792a;                   // -> wr_test122_dec_35.
      R0 = DM(-19, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbe791a;                   // -> wr_test122_else_37.
      R0 = R0 - 1;
      DM(-19, I3) = R0;
      JUMP 0xbe7927;                         // -> wr_test122_fi_38.
.GLOBAL wr_test122_else_37.;
wr_test122_else_37.:
      R6 = DM(0x2e54f4);
      F5 = F5 + F6;
      COMP(F5, F15);
      IF LT JUMP 0xbe7927;                   // -> wr_test122_else_39.
      R5 = 0x3f800000;                  // 1.0
      DM(-20, I3) = R5;
.GLOBAL wr_test122_else_39.;
wr_test122_else_39.:
.GLOBAL wr_test122_fi_38.;
wr_test122_fi_38.:
      JUMP 0xbe7936;                         // -> wr_test122_ad_36.
.GLOBAL wr_test122_dec_35.;
wr_test122_dec_35.:
      R6 = DM(0x2e5504);
      F6 = F6 - F5, R7 = DM(-28, I5);
      F6 = F6 * F7;
      F5 = F5 + F6, R6 = DM(-26, I5);
      F5 = MAX(F5, F6);
.GLOBAL wr_test122_ad_36.;
wr_test122_ad_36.:
      F3 = F15 - F5, R7 = DM(0, I3);
      DM(-21, I3) = R5;
      F6 = F3 * F7;
      F5 = F5 + F6;
      F5 = F5 * F14;
      F4 = F4 * F5;
      DM(-23, I3) = R4;
      F10 = PASS F4;
      R12 = 0x3eff64c1;                 // 0.4988155663013458
      F10 = F10 * F12;
      R13 = PASS R13;
      IF EQ R10 = R10 - R10;
      DM(I4, M6) = F10;
      R9 = R9 - 1;
      IF NE JUMP 0xbe76a3;                   // -> wr_test122_loop_3.
      JUMP 0xbe7c52;                         // -> wr_test122_fi_40.
.GLOBAL wr_test122_else_2.;
wr_test122_else_2.:
      R9 = 0x20;
.GLOBAL wr_test122_loop_41.;
wr_test122_loop_41.:
      R10 = 0x0;                        // 0.0
      R2 = DM(-6, I3);
      R6 = DM(0x2e5568);
      F6 = F2 + F6;
      COMP(F6, F15);
      IF GE F6 = F6 - F15;
      DM(-6, I3) = R6;
      R14 = DM(0x2e5580);
      R14 = PASS R14;
      IF NE JUMP 0xbe7975;                   // -> wr_test122_else_42.
      R5 = DM(-5, I3);
      DM(-4, I3) = R5;
      R4 = 0x0;                         // 0.0
      JUMP 0xbe79b1;                         // -> wr_test122_fi_43.
.GLOBAL wr_test122_else_42.;
wr_test122_else_42.:
      R4 = 0x0;                         // 0.0
      R5 = DM(-5, I3);
      R6 = DM(-4, I3);
      DM(-4, I3) = R5;
      F5 = F5 + F6, R6 = DM(7, I5);
      F5 = F5 * F6;
      F4 = F4 + F5;
      F4 = F4 + F2;
      R0 = TRUNC F4;
      F1 = FLOAT R0 BY R8;
      COMP(F4, F1);
      IF GE JUMP 0xbe798c;                   // -> wr_test122_else_44.
      F1 = F1 - F15;
.GLOBAL wr_test122_else_44.;
wr_test122_else_44.:
      F4 = F4 - F1;
      R12 = 0x43800000;                 // 256.0
      F4 = F4 * F12;
      F4 = MAX(F4, F8);
      R12 = 0x437fffbe;                 // 255.99899291992188
      F4 = MIN(F4, F12);
      R0 = TRUNC F4;
      F1 = FLOAT R0 BY R8;
      F1 = F4 - F1;
      R0 = LSHIFT R0 BY 2;
      R12 = 0x2e4b00;
      R0 = R12 + R0;
      I1 = R0;
      R2 = DM(0, I1);
      R3 = DM(1, I1);
      F3 = F3 - F2;
      F3 = F1 * F3;
      F4 = F2 + F3;
.GLOBAL wr_test122_fi_43.;
wr_test122_fi_43.:
      R7 = DM(0x2e55d4);
      COMP(R7, R15), R5 = DM(23, I3);
      DM(23, I3) = R4;
      IF EQ JUMP 0xbe79c7;                   // -> wr_test122_flat_45.
      F4 = F4 * F7, R7 = DM(28, I5);
      F5 = F5 * F7, R6 = DM(27, I3);
      F4 = F4 + F5, R7 = DM(29, I5);
      F6 = F6 * F7;
      F4 = F4 + F6;
.GLOBAL wr_test122_flat_45.;
wr_test122_flat_45.:
      DM(27, I3) = R4;
      R0 = DM(-2, I3);
      R0 = PASS R0, R5 = DM(-3, I3);
      IF NE JUMP 0xbe79ed;                   // -> wr_test122_dec_46.
      R0 = DM(-1, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbe79dd;                   // -> wr_test122_else_48.
      R0 = R0 - 1;
      DM(-1, I3) = R0;
      JUMP 0xbe79ea;                         // -> wr_test122_fi_49.
.GLOBAL wr_test122_else_48.;
wr_test122_else_48.:
      R6 = DM(0x2e556c);
      F5 = F5 + F6;
      COMP(F5, F15);
      IF LT JUMP 0xbe79ea;                   // -> wr_test122_else_50.
      R5 = 0x3f800000;                  // 1.0
      DM(-2, I3) = R5;
.GLOBAL wr_test122_else_50.;
wr_test122_else_50.:
.GLOBAL wr_test122_fi_49.;
wr_test122_fi_49.:
      JUMP 0xbe79f9;                         // -> wr_test122_ad_47.
.GLOBAL wr_test122_dec_46.;
wr_test122_dec_46.:
      R6 = DM(0x2e557c);
      F6 = F6 - F5, R7 = DM(2, I5);
      F6 = F6 * F7;
      F5 = F5 + F6, R6 = DM(4, I5);
      F5 = MAX(F5, F6);
.GLOBAL wr_test122_ad_47.;
wr_test122_ad_47.:
      F3 = F15 - F5, R7 = DM(3, I3);
      DM(-3, I3) = R5;
      F6 = F3 * F7;
      F5 = F5 + F6;
      F5 = F5 * F14;
      F4 = F4 * F5;
      R6 = DM(0x2e54bc);
      F4 = F4 * F6, DM(-5, I3) = R4;
      F10 = F10 + F4, R2 = DM(-12, I3);
      R6 = DM(0x2e5540);
      F6 = F2 + F6;
      COMP(F6, F15);
      IF GE F6 = F6 - F15;
      DM(-12, I3) = R6;
      R14 = DM(0x2e5558);
      R14 = PASS R14;
      IF NE JUMP 0xbe7a27;                   // -> wr_test122_else_51.
      R5 = DM(-11, I3);
      DM(-10, I3) = R5;
      R4 = 0x0;                         // 0.0
      JUMP 0xbe7a69;                         // -> wr_test122_fi_52.
.GLOBAL wr_test122_else_51.;
wr_test122_else_51.:
      R5 = DM(-5, I3);
      R6 = DM(0x2e54e0);
      F4 = F5 * F6;
      F4 = F4 * F11, R5 = DM(-11, I3);
      R6 = DM(-10, I3);
      DM(-10, I3) = R5;
      F5 = F5 + F6, R6 = DM(-3, I5);
      F5 = F5 * F6;
      F4 = F4 + F5;
      F4 = F4 + F2;
      R0 = TRUNC F4;
      F1 = FLOAT R0 BY R8;
      COMP(F4, F1);
      IF GE JUMP 0xbe7a44;                   // -> wr_test122_else_53.
      F1 = F1 - F15;
.GLOBAL wr_test122_else_53.;
wr_test122_else_53.:
      F4 = F4 - F1;
      R12 = 0x43800000;                 // 256.0
      F4 = F4 * F12;
      F4 = MAX(F4, F8);
      R12 = 0x437fffbe;                 // 255.99899291992188
      F4 = MIN(F4, F12);
      R0 = TRUNC F4;
      F1 = FLOAT R0 BY R8;
      F1 = F4 - F1;
      R0 = LSHIFT R0 BY 2;
      R12 = 0x2e4b00;
      R0 = R12 + R0;
      I1 = R0;
      R2 = DM(0, I1);
      R3 = DM(1, I1);
      F3 = F3 - F2;
      F3 = F1 * F3;
      F4 = F2 + F3;
.GLOBAL wr_test122_fi_52.;
wr_test122_fi_52.:
      R7 = DM(0x2e55c8);
      COMP(R7, R15), R5 = DM(22, I3);
      DM(22, I3) = R4;
      IF EQ JUMP 0xbe7a7f;                   // -> wr_test122_flat_54.
      F4 = F4 * F7, R7 = DM(25, I5);
      F5 = F5 * F7, R6 = DM(26, I3);
      F4 = F4 + F5, R7 = DM(26, I5);
      F6 = F6 * F7;
      F4 = F4 + F6;
.GLOBAL wr_test122_flat_54.;
wr_test122_flat_54.:
      DM(26, I3) = R4;
      R0 = DM(-8, I3);
      R0 = PASS R0, R5 = DM(-9, I3);
      IF NE JUMP 0xbe7aa5;                   // -> wr_test122_dec_55.
      R0 = DM(-7, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbe7a95;                   // -> wr_test122_else_57.
      R0 = R0 - 1;
      DM(-7, I3) = R0;
      JUMP 0xbe7aa2;                         // -> wr_test122_fi_58.
.GLOBAL wr_test122_else_57.;
wr_test122_else_57.:
      R6 = DM(0x2e5544);
      F5 = F5 + F6;
      COMP(F5, F15);
      IF LT JUMP 0xbe7aa2;                   // -> wr_test122_else_59.
      R5 = 0x3f800000;                  // 1.0
      DM(-8, I3) = R5;
.GLOBAL wr_test122_else_59.;
wr_test122_else_59.:
.GLOBAL wr_test122_fi_58.;
wr_test122_fi_58.:
      JUMP 0xbe7ab1;                         // -> wr_test122_ad_56.
.GLOBAL wr_test122_dec_55.;
wr_test122_dec_55.:
      R6 = DM(0x2e5554);
      F6 = F6 - F5, R7 = DM(-8, I5);
      F6 = F6 * F7;
      F5 = F5 + F6, R6 = DM(-6, I5);
      F5 = MAX(F5, F6);
.GLOBAL wr_test122_ad_56.;
wr_test122_ad_56.:
      F3 = F15 - F5, R7 = DM(2, I3);
      DM(-9, I3) = R5;
      F6 = F3 * F7;
      F5 = F5 + F6;
      F5 = F5 * F14;
      F4 = F4 * F5;
      R6 = DM(0x2e54b8);
      F4 = F4 * F6, DM(-11, I3) = R4;
      F10 = F10 + F4, R2 = DM(-18, I3);
      R6 = DM(0x2e5518);
      F6 = F2 + F6;
      COMP(F6, F15);
      IF GE F6 = F6 - F15;
      DM(-18, I3) = R6;
      R14 = DM(0x2e5530);
      R14 = PASS R14;
      IF NE JUMP 0xbe7adf;                   // -> wr_test122_else_60.
      R5 = DM(-17, I3);
      DM(-16, I3) = R5;
      R4 = 0x0;                         // 0.0
      JUMP 0xbe7b27;                         // -> wr_test122_fi_61.
.GLOBAL wr_test122_else_60.;
wr_test122_else_60.:
      R5 = DM(-11, I3);
      R6 = DM(0x2e54d0);
      F4 = F5 * F6, R5 = DM(-5, I3);
      R6 = DM(0x2e54d4);
      F5 = F5 * F6;
      F4 = F4 + F5;
      F4 = F4 * F11, R5 = DM(-17, I3);
      R6 = DM(-16, I3);
      DM(-16, I3) = R5;
      F5 = F5 + F6, R6 = DM(-13, I5);
      F5 = F5 * F6;
      F4 = F4 + F5;
      F4 = F4 + F2;
      R0 = TRUNC F4;
      F1 = FLOAT R0 BY R8;
      COMP(F4, F1);
      IF GE JUMP 0xbe7b02;                   // -> wr_test122_else_62.
      F1 = F1 - F15;
.GLOBAL wr_test122_else_62.;
wr_test122_else_62.:
      F4 = F4 - F1;
      R12 = 0x43800000;                 // 256.0
      F4 = F4 * F12;
      F4 = MAX(F4, F8);
      R12 = 0x437fffbe;                 // 255.99899291992188
      F4 = MIN(F4, F12);
      R0 = TRUNC F4;
      F1 = FLOAT R0 BY R8;
      F1 = F4 - F1;
      R0 = LSHIFT R0 BY 2;
      R12 = 0x2e4b00;
      R0 = R12 + R0;
      I1 = R0;
      R2 = DM(0, I1);
      R3 = DM(1, I1);
      F3 = F3 - F2;
      F3 = F1 * F3;
      F4 = F2 + F3;
.GLOBAL wr_test122_fi_61.;
wr_test122_fi_61.:
      R7 = DM(0x2e55bc);
      COMP(R7, R15), R5 = DM(21, I3);
      DM(21, I3) = R4;
      IF EQ JUMP 0xbe7b3d;                   // -> wr_test122_flat_63.
      F4 = F4 * F7, R7 = DM(22, I5);
      F5 = F5 * F7, R6 = DM(25, I3);
      F4 = F4 + F5, R7 = DM(23, I5);
      F6 = F6 * F7;
      F4 = F4 + F6;
.GLOBAL wr_test122_flat_63.;
wr_test122_flat_63.:
      DM(25, I3) = R4;
      R0 = DM(-14, I3);
      R0 = PASS R0, R5 = DM(-15, I3);
      IF NE JUMP 0xbe7b63;                   // -> wr_test122_dec_64.
      R0 = DM(-13, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbe7b53;                   // -> wr_test122_else_66.
      R0 = R0 - 1;
      DM(-13, I3) = R0;
      JUMP 0xbe7b60;                         // -> wr_test122_fi_67.
.GLOBAL wr_test122_else_66.;
wr_test122_else_66.:
      R6 = DM(0x2e551c);
      F5 = F5 + F6;
      COMP(F5, F15);
      IF LT JUMP 0xbe7b60;                   // -> wr_test122_else_68.
      R5 = 0x3f800000;                  // 1.0
      DM(-14, I3) = R5;
.GLOBAL wr_test122_else_68.;
wr_test122_else_68.:
.GLOBAL wr_test122_fi_67.;
wr_test122_fi_67.:
      JUMP 0xbe7b6f;                         // -> wr_test122_ad_65.
.GLOBAL wr_test122_dec_64.;
wr_test122_dec_64.:
      R6 = DM(0x2e552c);
      F6 = F6 - F5, R7 = DM(-18, I5);
      F6 = F6 * F7;
      F5 = F5 + F6, R6 = DM(-16, I5);
      F5 = MAX(F5, F6);
.GLOBAL wr_test122_ad_65.;
wr_test122_ad_65.:
      F3 = F15 - F5, R7 = DM(1, I3);
      DM(-15, I3) = R5;
      F6 = F3 * F7;
      F5 = F5 + F6;
      F5 = F5 * F14;
      F4 = F4 * F5;
      R6 = DM(0x2e54b4);
      F4 = F4 * F6, DM(-17, I3) = R4;
      F10 = F10 + F4, R2 = DM(-24, I3);
      R6 = DM(0x2e54f0);
      F6 = F2 + F6;
      COMP(F6, F15);
      IF GE F6 = F6 - F15;
      DM(-24, I3) = R6;
      R14 = DM(0x2e5508);
      R14 = PASS R14;
      IF NE JUMP 0xbe7b9d;                   // -> wr_test122_else_69.
      R5 = DM(-23, I3);
      DM(-22, I3) = R5;
      R4 = 0x0;                         // 0.0
      JUMP 0xbe7bec;                         // -> wr_test122_fi_70.
.GLOBAL wr_test122_else_69.;
wr_test122_else_69.:
      R5 = DM(-17, I3);
      R6 = DM(0x2e54c0);
      F4 = F5 * F6, R5 = DM(-11, I3);
      R6 = DM(0x2e54c4);
      F5 = F5 * F6;
      F4 = F4 + F5, R5 = DM(-5, I3);
      R6 = DM(0x2e54c8);
      F5 = F5 * F6;
      F4 = F4 + F5;
      F4 = F4 * F11, R5 = DM(-23, I3);
      R6 = DM(-22, I3);
      DM(-22, I3) = R5;
      F5 = F5 + F6, R6 = DM(-23, I5);
      F5 = F5 * F6;
      F4 = F4 + F5;
      F4 = F4 + F2;
      R0 = TRUNC F4;
      F1 = FLOAT R0 BY R8;
      COMP(F4, F1);
      IF GE JUMP 0xbe7bc7;                   // -> wr_test122_else_71.
      F1 = F1 - F15;
.GLOBAL wr_test122_else_71.;
wr_test122_else_71.:
      F4 = F4 - F1;
      R12 = 0x43800000;                 // 256.0
      F4 = F4 * F12;
      F4 = MAX(F4, F8);
      R12 = 0x437fffbe;                 // 255.99899291992188
      F4 = MIN(F4, F12);
      R0 = TRUNC F4;
      F1 = FLOAT R0 BY R8;
      F1 = F4 - F1;
      R0 = LSHIFT R0 BY 2;
      R12 = 0x2e4b00;
      R0 = R12 + R0;
      I1 = R0;
      R2 = DM(0, I1);
      R3 = DM(1, I1);
      F3 = F3 - F2;
      F3 = F1 * F3;
      F4 = F2 + F3;
.GLOBAL wr_test122_fi_70.;
wr_test122_fi_70.:
      R7 = DM(0x2e55b0);
      COMP(R7, R15), R5 = DM(20, I3);
      DM(20, I3) = R4;
      IF EQ JUMP 0xbe7c02;                   // -> wr_test122_flat_72.
      F4 = F4 * F7, R7 = DM(19, I5);
      F5 = F5 * F7, R6 = DM(24, I3);
      F4 = F4 + F5, R7 = DM(20, I5);
      F6 = F6 * F7;
      F4 = F4 + F6;
.GLOBAL wr_test122_flat_72.;
wr_test122_flat_72.:
      DM(24, I3) = R4;
      R0 = DM(-20, I3);
      R0 = PASS R0, R5 = DM(-21, I3);
      IF NE JUMP 0xbe7c28;                   // -> wr_test122_dec_73.
      R0 = DM(-19, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbe7c18;                   // -> wr_test122_else_75.
      R0 = R0 - 1;
      DM(-19, I3) = R0;
      JUMP 0xbe7c25;                         // -> wr_test122_fi_76.
.GLOBAL wr_test122_else_75.;
wr_test122_else_75.:
      R6 = DM(0x2e54f4);
      F5 = F5 + F6;
      COMP(F5, F15);
      IF LT JUMP 0xbe7c25;                   // -> wr_test122_else_77.
      R5 = 0x3f800000;                  // 1.0
      DM(-20, I3) = R5;
.GLOBAL wr_test122_else_77.;
wr_test122_else_77.:
.GLOBAL wr_test122_fi_76.;
wr_test122_fi_76.:
      JUMP 0xbe7c34;                         // -> wr_test122_ad_74.
.GLOBAL wr_test122_dec_73.;
wr_test122_dec_73.:
      R6 = DM(0x2e5504);
      F6 = F6 - F5, R7 = DM(-28, I5);
      F6 = F6 * F7;
      F5 = F5 + F6, R6 = DM(-26, I5);
      F5 = MAX(F5, F6);
.GLOBAL wr_test122_ad_74.;
wr_test122_ad_74.:
      F3 = F15 - F5, R7 = DM(0, I3);
      DM(-21, I3) = R5;
      F6 = F3 * F7;
      F5 = F5 + F6;
      F5 = F5 * F14;
      F4 = F4 * F5;
      R6 = DM(0x2e54b0);
      F4 = F4 * F6, DM(-23, I3) = R4;
      F10 = F10 + F4;
      R12 = 0x3eff64c1;                 // 0.4988155663013458
      F10 = F10 * F12;
      R13 = PASS R13;
      IF EQ R10 = R10 - R10;
      DM(I4, M6) = F10;
      R9 = R9 - 1;
      IF NE JUMP 0xbe7956;                   // -> wr_test122_loop_41.
.GLOBAL wr_test122_fi_40.;
wr_test122_fi_40.:
      JUMP 0xbe82c9;                         // -> wr_test122_fi_78.
.GLOBAL wr_test122_else_1.;
wr_test122_else_1.:
      R14 = 0x0;
      R12 = 0x3e3d3c36;                 // 0.18479999899864197
      DM(0x2e5260) = R12;
      R12 = 0x3f7f65fe;                 // 0.9976500272750854
      DM(0x2e5264) = R12;
      R12 = 0x3dcad8a1;                 // 0.0990459993481636
      DM(0x2e5268) = R12;
      R12 = 0x3f76872b;                 // 0.9629999995231628
      DM(0x2e526c) = R12;
      R12 = 0x3e97d0ff;                 // 0.29651638865470886
      DM(0x2e5270) = R12;
      R12 = 0x3f11eb85;                 // 0.5699999928474426
      DM(0x2e5274) = R12;
      R12 = 0x3f86be8c;                 // 1.052690029144287
      DM(0x2e5278) = R12;
      R12 = 0x3e6b851f;                 // 0.23000000417232513
      DM(0x2e527c) = R12;
      R9 = 0x20;
.GLOBAL wr_test122_loop_79.;
wr_test122_loop_79.:
      R10 = 0x0;                        // 0.0
      R2 = DM(-6, I3);
      R6 = DM(0x2e5568);
      F6 = F2 + F6, R8 = DM(13, I5);
      COMP(F6, F15);
      IF GE F6 = F6 - F15;
      R12 = 0x8;
      COMP(R8, R12), DM(-6, I3) = R6;
      IF LT JUMP 0xbe7cf4;                   // -> wr_test122_tonal_80.
      R5 = DM(-5, I3);
      DM(-4, I3) = R5;
      R4 = DM(4, I3);
      R5 = LSHIFT R4 BY 13;
      R4 = R4 XOR R5;
      R5 = LSHIFT R4 BY -17;
      R4 = R4 XOR R5;
      R5 = LSHIFT R4 BY 5;
      R4 = R4 XOR R5;
      R12 = -0x1f;
      F0 = FLOAT R4 BY R12, DM(4, I3) = R4;
      F4 = PASS F0;
      R12 = 0x9;
      COMP(R8, R12);
      IF NE JUMP 0xbe7cf1;                   // -> wr_test122_else_82.
      R12 = 0x2e5260;
      I1 = R12;
      R5 = DM(0, I1);
      F7 = F0 * F5, R5 = DM(1, I1);
      R1 = DM(17, I3);
      F1 = F1 * F5, R5 = DM(2, I1);
      F6 = F0 * F5, R5 = DM(3, I1);
      F2 = F1 + F6, R1 = DM(18, I3);
      F7 = F7 + F2, DM(17, I3) = R2;
      F1 = F1 * F5, R5 = DM(4, I1);
      F6 = F0 * F5, R5 = DM(5, I1);
      F2 = F1 + F6, R1 = DM(19, I3);
      F7 = F7 + F2, DM(18, I3) = R2;
      F1 = F1 * F5, R5 = DM(6, I1);
      F6 = F0 * F5, R5 = DM(7, I1);
      F2 = F1 + F6;
      F7 = F7 + F2, DM(19, I3) = R2;
      F4 = F7 * F5;
      F4 = CLIP F4 BY F15;
.GLOBAL wr_test122_else_82.;
wr_test122_else_82.:
      JUMP 0xbe7da3;                         // -> wr_test122_nextop_81.
.GLOBAL wr_test122_tonal_80.;
wr_test122_tonal_80.:
      R0 = DM(0x2e5584);
      R1 = R0 OR R11;
      IF NE JUMP 0xbe7d0a;                   // -> wr_test122_modulated_83.
      R5 = DM(-5, I3);
      DM(-4, I3) = R5;
      F4 = PASS F2;
      COMP(F4, F15);
      IF LT JUMP 0xbe7d07;                   // -> wr_test122_else_85.
      F4 = F4 - F15;
.GLOBAL wr_test122_else_85.;
wr_test122_else_85.:
      JUMP 0xbe7d20;                         // -> wr_test122_lookup_84.
.GLOBAL wr_test122_modulated_83.;
wr_test122_modulated_83.:
      R4 = 0x0;                         // 0.0
      R5 = DM(-5, I3);
      R6 = DM(-4, I3);
      F5 = F5 + F6, DM(-4, I3) = R5;
      F5 = F5 * F0;
      F4 = F4 + F5;
      F4 = F4 + F2;
      R0 = TRUNC F4;
      F1 = FLOAT R0 BY R14;
      COMP(F4, F1);
      IF GE JUMP 0xbe7d1f;                   // -> wr_test122_else_86.
      F1 = F1 - F15;
.GLOBAL wr_test122_else_86.;
wr_test122_else_86.:
      F4 = F4 - F1;
.GLOBAL wr_test122_lookup_84.;
wr_test122_lookup_84.:
      R12 = 0x3;
      COMP(R8, R12);
      IF LT JUMP 0xbe7d54;                   // -> wr_test122_low_87.
      IF EQ JUMP 0xbe7d41;                   // -> wr_test122_half_90.
      R12 = 0x6;
      COMP(R8, R12);
      IF LT JUMP 0xbe7d6e;                   // -> wr_test122_sin_88.
      R12 = 0x6;
      COMP(R8, R12);
      IF NE JUMP 0xbe7d3b;                   // -> wr_test122_else_92.
      R6 = 0x3e800000;                  // 0.25
      JUMP 0xbe7d3e;                         // -> wr_test122_fi_93.
.GLOBAL wr_test122_else_92.;
wr_test122_else_92.:
      R6 = 0x3e000000;                  // 0.125
.GLOBAL wr_test122_fi_93.;
wr_test122_fi_93.:
      JUMP 0xbe7d44;                         // -> wr_test122_pulse_91.
.GLOBAL wr_test122_half_90.;
wr_test122_half_90.:
      R6 = 0x3f000000;                  // 0.5
.GLOBAL wr_test122_pulse_91.;
wr_test122_pulse_91.:
      COMP(F4, F6);
      IF GE JUMP 0xbe7d4e;                   // -> wr_test122_else_94.
      R4 = 0x3f800000;                  // 1.0
      JUMP 0xbe7d51;                         // -> wr_test122_fi_95.
.GLOBAL wr_test122_else_94.;
wr_test122_else_94.:
      R4 = -0x40800000;                 // -1.0
.GLOBAL wr_test122_fi_95.;
wr_test122_fi_95.:
      JUMP 0xbe7da3;                         // -> wr_test122_shape_89.
.GLOBAL wr_test122_low_87.;
wr_test122_low_87.:
      R8 = PASS R8;
      IF EQ JUMP 0xbe7d6e;                   // -> wr_test122_sin_88.
      R12 = 0x40000000;                 // 2.0
      F4 = F4 * F12;
      F4 = F4 - F15;
      R12 = 0x1;
      COMP(R8, R12);
      IF NE JUMP 0xbe7d6b;                   // -> wr_test122_else_96.
      F4 = ABS F4;
      R12 = 0x40000000;                 // 2.0
      F4 = F4 * F12;
      F4 = F15 - F4;
.GLOBAL wr_test122_else_96.;
wr_test122_else_96.:
      JUMP 0xbe7da3;                         // -> wr_test122_shape_89.
.GLOBAL wr_test122_sin_88.;
wr_test122_sin_88.:
      R12 = 0x43800000;                 // 256.0
      F4 = F4 * F12;
      F4 = MAX(F4, F14);
      R12 = 0x437fffbe;                 // 255.99899291992188
      F4 = MIN(F4, F12);
      R0 = TRUNC F4;
      F1 = FLOAT R0 BY R14;
      F1 = F4 - F1;
      R0 = LSHIFT R0 BY 2;
      R12 = 0x2e4b00;
      R0 = R12 + R0;
      I1 = R0;
      R2 = DM(0, I1);
      R3 = DM(1, I1);
      F3 = F3 - F2;
      F3 = F1 * F3;
      F4 = F2 + F3;
      R8 = PASS R8;
      IF EQ JUMP 0xbe7da3;                   // -> wr_test122_else_97.
      R12 = 0x4;
      COMP(R8, R12);
      IF NE JUMP 0xbe7da1;                   // -> wr_test122_else_98.
      F4 = MAX(F4, F14);
      JUMP 0xbe7da3;                         // -> wr_test122_fi_99.
.GLOBAL wr_test122_else_98.;
wr_test122_else_98.:
      F4 = ABS F4;
.GLOBAL wr_test122_fi_99.;
wr_test122_fi_99.:
.GLOBAL wr_test122_else_97.;
wr_test122_else_97.:
.GLOBAL wr_test122_shape_89.;
wr_test122_shape_89.:
.GLOBAL wr_test122_nextop_81.;
wr_test122_nextop_81.:
      R7 = DM(0x2e55d4);
      COMP(R7, R15), R5 = DM(23, I3);
      DM(23, I3) = R4;
      IF EQ JUMP 0xbe7db9;                   // -> wr_test122_flat_100.
      F4 = F4 * F7, R7 = DM(28, I5);
      F5 = F5 * F7, R6 = DM(27, I3);
      F4 = F4 + F5, R7 = DM(29, I5);
      F6 = F6 * F7;
      F4 = F4 + F6;
.GLOBAL wr_test122_flat_100.;
wr_test122_flat_100.:
      DM(27, I3) = R4;
      R0 = DM(-2, I3);
      R0 = PASS R0, R5 = DM(-3, I3);
      IF NE JUMP 0xbe7ddf;                   // -> wr_test122_dec_101.
      R0 = DM(-1, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbe7dcf;                   // -> wr_test122_else_103.
      R0 = R0 - 1;
      DM(-1, I3) = R0;
      JUMP 0xbe7ddc;                         // -> wr_test122_fi_104.
.GLOBAL wr_test122_else_103.;
wr_test122_else_103.:
      R6 = DM(0x2e556c);
      F5 = F5 + F6;
      COMP(F5, F15);
      IF LT JUMP 0xbe7ddc;                   // -> wr_test122_else_105.
      R5 = 0x3f800000;                  // 1.0
      DM(-2, I3) = R5;
.GLOBAL wr_test122_else_105.;
wr_test122_else_105.:
.GLOBAL wr_test122_fi_104.;
wr_test122_fi_104.:
      JUMP 0xbe7deb;                         // -> wr_test122_ad_102.
.GLOBAL wr_test122_dec_101.;
wr_test122_dec_101.:
      R6 = DM(0x2e557c);
      F6 = F6 - F5, R7 = DM(2, I5);
      F6 = F6 * F7;
      F5 = F5 + F6, R6 = DM(4, I5);
      F5 = MAX(F5, F6);
.GLOBAL wr_test122_ad_102.;
wr_test122_ad_102.:
      F3 = F15 - F5, R7 = DM(3, I3);
      R6 = DM(0x2e5588);
      COMP(R6, R7), DM(-3, I3) = R5;
      IF EQ JUMP 0xbe7e00;                   // -> wr_test122_level_106.
      F6 = F6 - F7;
      R12 = 0x3c2aaaab;                 // 0.010416666977107525
      F6 = CLIP F6 BY F12;
      F7 = F7 + F6;
      DM(3, I3) = R7;
.GLOBAL wr_test122_level_106.;
wr_test122_level_106.:
      F6 = F3 * F7;
      F5 = F5 + F6, R12 = DM(6, I5);
      F5 = F5 * F12;
      F4 = F4 * F5;
      R6 = DM(0x2e54bc);
      F4 = F4 * F6, DM(-5, I3) = R4;
      F10 = F10 + F4, R2 = DM(-12, I3);
      R6 = DM(0x2e5540);
      F6 = F2 + F6, R8 = DM(12, I5);
      COMP(F6, F15);
      IF GE F6 = F6 - F15;
      R12 = 0x8;
      COMP(R8, R12), DM(-12, I3) = R6;
      IF LT JUMP 0xbe7e77;                   // -> wr_test122_tonal_107.
      R5 = DM(-11, I3);
      DM(-10, I3) = R5;
      R4 = DM(4, I3);
      R5 = LSHIFT R4 BY 13;
      R4 = R4 XOR R5;
      R5 = LSHIFT R4 BY -17;
      R4 = R4 XOR R5;
      R5 = LSHIFT R4 BY 5;
      R4 = R4 XOR R5;
      R12 = -0x1f;
      F0 = FLOAT R4 BY R12, DM(4, I3) = R4;
      F4 = PASS F0;
      R12 = 0x9;
      COMP(R8, R12);
      IF NE JUMP 0xbe7e74;                   // -> wr_test122_else_109.
      R12 = 0x2e5260;
      I1 = R12;
      R5 = DM(0, I1);
      F7 = F0 * F5, R5 = DM(1, I1);
      R1 = DM(14, I3);
      F1 = F1 * F5, R5 = DM(2, I1);
      F6 = F0 * F5, R5 = DM(3, I1);
      F2 = F1 + F6, R1 = DM(15, I3);
      F7 = F7 + F2, DM(14, I3) = R2;
      F1 = F1 * F5, R5 = DM(4, I1);
      F6 = F0 * F5, R5 = DM(5, I1);
      F2 = F1 + F6, R1 = DM(16, I3);
      F7 = F7 + F2, DM(15, I3) = R2;
      F1 = F1 * F5, R5 = DM(6, I1);
      F6 = F0 * F5, R5 = DM(7, I1);
      F2 = F1 + F6;
      F7 = F7 + F2, DM(16, I3) = R2;
      F4 = F7 * F5;
      F4 = CLIP F4 BY F15;
.GLOBAL wr_test122_else_109.;
wr_test122_else_109.:
      JUMP 0xbe7f2c;                         // -> wr_test122_nextop_108.
.GLOBAL wr_test122_tonal_107.;
wr_test122_tonal_107.:
      R0 = DM(0x2e555c);
      R1 = R0 OR R11;
      IF NE JUMP 0xbe7e8d;                   // -> wr_test122_modulated_110.
      R5 = DM(-11, I3);
      DM(-10, I3) = R5;
      F4 = PASS F2;
      COMP(F4, F15);
      IF LT JUMP 0xbe7e8a;                   // -> wr_test122_else_112.
      F4 = F4 - F15;
.GLOBAL wr_test122_else_112.;
wr_test122_else_112.:
      JUMP 0xbe7ea9;                         // -> wr_test122_lookup_111.
.GLOBAL wr_test122_modulated_110.;
wr_test122_modulated_110.:
      R5 = DM(-5, I3);
      R6 = DM(0x2e54e0);
      F4 = F5 * F6;
      F4 = F4 * F11, R5 = DM(-11, I3);
      R6 = DM(-10, I3);
      F5 = F5 + F6, DM(-10, I3) = R5;
      F5 = F5 * F0;
      F4 = F4 + F5;
      F4 = F4 + F2;
      R0 = TRUNC F4;
      F1 = FLOAT R0 BY R14;
      COMP(F4, F1);
      IF GE JUMP 0xbe7ea8;                   // -> wr_test122_else_113.
      F1 = F1 - F15;
.GLOBAL wr_test122_else_113.;
wr_test122_else_113.:
      F4 = F4 - F1;
.GLOBAL wr_test122_lookup_111.;
wr_test122_lookup_111.:
      R12 = 0x3;
      COMP(R8, R12);
      IF LT JUMP 0xbe7edd;                   // -> wr_test122_low_114.
      IF EQ JUMP 0xbe7eca;                   // -> wr_test122_half_117.
      R12 = 0x6;
      COMP(R8, R12);
      IF LT JUMP 0xbe7ef7;                   // -> wr_test122_sin_115.
      R12 = 0x6;
      COMP(R8, R12);
      IF NE JUMP 0xbe7ec4;                   // -> wr_test122_else_119.
      R6 = 0x3e800000;                  // 0.25
      JUMP 0xbe7ec7;                         // -> wr_test122_fi_120.
.GLOBAL wr_test122_else_119.;
wr_test122_else_119.:
      R6 = 0x3e000000;                  // 0.125
.GLOBAL wr_test122_fi_120.;
wr_test122_fi_120.:
      JUMP 0xbe7ecd;                         // -> wr_test122_pulse_118.
.GLOBAL wr_test122_half_117.;
wr_test122_half_117.:
      R6 = 0x3f000000;                  // 0.5
.GLOBAL wr_test122_pulse_118.;
wr_test122_pulse_118.:
      COMP(F4, F6);
      IF GE JUMP 0xbe7ed7;                   // -> wr_test122_else_121.
      R4 = 0x3f800000;                  // 1.0
      JUMP 0xbe7eda;                         // -> wr_test122_fi_122.
.GLOBAL wr_test122_else_121.;
wr_test122_else_121.:
      R4 = -0x40800000;                 // -1.0
.GLOBAL wr_test122_fi_122.;
wr_test122_fi_122.:
      JUMP 0xbe7f2c;                         // -> wr_test122_shape_116.
.GLOBAL wr_test122_low_114.;
wr_test122_low_114.:
      R8 = PASS R8;
      IF EQ JUMP 0xbe7ef7;                   // -> wr_test122_sin_115.
      R12 = 0x40000000;                 // 2.0
      F4 = F4 * F12;
      F4 = F4 - F15;
      R12 = 0x1;
      COMP(R8, R12);
      IF NE JUMP 0xbe7ef4;                   // -> wr_test122_else_123.
      F4 = ABS F4;
      R12 = 0x40000000;                 // 2.0
      F4 = F4 * F12;
      F4 = F15 - F4;
.GLOBAL wr_test122_else_123.;
wr_test122_else_123.:
      JUMP 0xbe7f2c;                         // -> wr_test122_shape_116.
.GLOBAL wr_test122_sin_115.;
wr_test122_sin_115.:
      R12 = 0x43800000;                 // 256.0
      F4 = F4 * F12;
      F4 = MAX(F4, F14);
      R12 = 0x437fffbe;                 // 255.99899291992188
      F4 = MIN(F4, F12);
      R0 = TRUNC F4;
      F1 = FLOAT R0 BY R14;
      F1 = F4 - F1;
      R0 = LSHIFT R0 BY 2;
      R12 = 0x2e4b00;
      R0 = R12 + R0;
      I1 = R0;
      R2 = DM(0, I1);
      R3 = DM(1, I1);
      F3 = F3 - F2;
      F3 = F1 * F3;
      F4 = F2 + F3;
      R8 = PASS R8;
      IF EQ JUMP 0xbe7f2c;                   // -> wr_test122_else_124.
      R12 = 0x4;
      COMP(R8, R12);
      IF NE JUMP 0xbe7f2a;                   // -> wr_test122_else_125.
      F4 = MAX(F4, F14);
      JUMP 0xbe7f2c;                         // -> wr_test122_fi_126.
.GLOBAL wr_test122_else_125.;
wr_test122_else_125.:
      F4 = ABS F4;
.GLOBAL wr_test122_fi_126.;
wr_test122_fi_126.:
.GLOBAL wr_test122_else_124.;
wr_test122_else_124.:
.GLOBAL wr_test122_shape_116.;
wr_test122_shape_116.:
.GLOBAL wr_test122_nextop_108.;
wr_test122_nextop_108.:
      R7 = DM(0x2e55c8);
      COMP(R7, R15), R5 = DM(22, I3);
      DM(22, I3) = R4;
      IF EQ JUMP 0xbe7f42;                   // -> wr_test122_flat_127.
      F4 = F4 * F7, R7 = DM(25, I5);
      F5 = F5 * F7, R6 = DM(26, I3);
      F4 = F4 + F5, R7 = DM(26, I5);
      F6 = F6 * F7;
      F4 = F4 + F6;
.GLOBAL wr_test122_flat_127.;
wr_test122_flat_127.:
      DM(26, I3) = R4;
      R0 = DM(-8, I3);
      R0 = PASS R0, R5 = DM(-9, I3);
      IF NE JUMP 0xbe7f68;                   // -> wr_test122_dec_128.
      R0 = DM(-7, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbe7f58;                   // -> wr_test122_else_130.
      R0 = R0 - 1;
      DM(-7, I3) = R0;
      JUMP 0xbe7f65;                         // -> wr_test122_fi_131.
.GLOBAL wr_test122_else_130.;
wr_test122_else_130.:
      R6 = DM(0x2e5544);
      F5 = F5 + F6;
      COMP(F5, F15);
      IF LT JUMP 0xbe7f65;                   // -> wr_test122_else_132.
      R5 = 0x3f800000;                  // 1.0
      DM(-8, I3) = R5;
.GLOBAL wr_test122_else_132.;
wr_test122_else_132.:
.GLOBAL wr_test122_fi_131.;
wr_test122_fi_131.:
      JUMP 0xbe7f74;                         // -> wr_test122_ad_129.
.GLOBAL wr_test122_dec_128.;
wr_test122_dec_128.:
      R6 = DM(0x2e5554);
      F6 = F6 - F5, R7 = DM(-8, I5);
      F6 = F6 * F7;
      F5 = F5 + F6, R6 = DM(-6, I5);
      F5 = MAX(F5, F6);
.GLOBAL wr_test122_ad_129.;
wr_test122_ad_129.:
      F3 = F15 - F5, R7 = DM(2, I3);
      R6 = DM(0x2e5560);
      COMP(R6, R7), DM(-9, I3) = R5;
      IF EQ JUMP 0xbe7f89;                   // -> wr_test122_level_133.
      F6 = F6 - F7;
      R12 = 0x3c2aaaab;                 // 0.010416666977107525
      F6 = CLIP F6 BY F12;
      F7 = F7 + F6;
      DM(2, I3) = R7;
.GLOBAL wr_test122_level_133.;
wr_test122_level_133.:
      F6 = F3 * F7;
      F5 = F5 + F6, R12 = DM(-4, I5);
      F5 = F5 * F12;
      F4 = F4 * F5;
      R6 = DM(0x2e54b8);
      F4 = F4 * F6, DM(-11, I3) = R4;
      F10 = F10 + F4, R2 = DM(-18, I3);
      R6 = DM(0x2e5518);
      F6 = F2 + F6, R8 = DM(11, I5);
      COMP(F6, F15);
      IF GE F6 = F6 - F15;
      R12 = 0x8;
      COMP(R8, R12), DM(-18, I3) = R6;
      IF LT JUMP 0xbe8000;                   // -> wr_test122_tonal_134.
      R5 = DM(-17, I3);
      DM(-16, I3) = R5;
      R4 = DM(4, I3);
      R5 = LSHIFT R4 BY 13;
      R4 = R4 XOR R5;
      R5 = LSHIFT R4 BY -17;
      R4 = R4 XOR R5;
      R5 = LSHIFT R4 BY 5;
      R4 = R4 XOR R5;
      R12 = -0x1f;
      F0 = FLOAT R4 BY R12, DM(4, I3) = R4;
      F4 = PASS F0;
      R12 = 0x9;
      COMP(R8, R12);
      IF NE JUMP 0xbe7ffd;                   // -> wr_test122_else_136.
      R12 = 0x2e5260;
      I1 = R12;
      R5 = DM(0, I1);
      F7 = F0 * F5, R5 = DM(1, I1);
      R1 = DM(11, I3);
      F1 = F1 * F5, R5 = DM(2, I1);
      F6 = F0 * F5, R5 = DM(3, I1);
      F2 = F1 + F6, R1 = DM(12, I3);
      F7 = F7 + F2, DM(11, I3) = R2;
      F1 = F1 * F5, R5 = DM(4, I1);
      F6 = F0 * F5, R5 = DM(5, I1);
      F2 = F1 + F6, R1 = DM(13, I3);
      F7 = F7 + F2, DM(12, I3) = R2;
      F1 = F1 * F5, R5 = DM(6, I1);
      F6 = F0 * F5, R5 = DM(7, I1);
      F2 = F1 + F6;
      F7 = F7 + F2, DM(13, I3) = R2;
      F4 = F7 * F5;
      F4 = CLIP F4 BY F15;
.GLOBAL wr_test122_else_136.;
wr_test122_else_136.:
      JUMP 0xbe80bb;                         // -> wr_test122_nextop_135.
.GLOBAL wr_test122_tonal_134.;
wr_test122_tonal_134.:
      R0 = DM(0x2e5534);
      R1 = R0 OR R11;
      IF NE JUMP 0xbe8016;                   // -> wr_test122_modulated_137.
      R5 = DM(-17, I3);
      DM(-16, I3) = R5;
      F4 = PASS F2;
      COMP(F4, F15);
      IF LT JUMP 0xbe8013;                   // -> wr_test122_else_139.
      F4 = F4 - F15;
.GLOBAL wr_test122_else_139.;
wr_test122_else_139.:
      JUMP 0xbe8038;                         // -> wr_test122_lookup_138.
.GLOBAL wr_test122_modulated_137.;
wr_test122_modulated_137.:
      R5 = DM(-11, I3);
      R6 = DM(0x2e54d0);
      F4 = F5 * F6, R5 = DM(-5, I3);
      R6 = DM(0x2e54d4);
      F5 = F5 * F6;
      F4 = F4 + F5;
      F4 = F4 * F11, R5 = DM(-17, I3);
      R6 = DM(-16, I3);
      F5 = F5 + F6, DM(-16, I3) = R5;
      F5 = F5 * F0;
      F4 = F4 + F5;
      F4 = F4 + F2;
      R0 = TRUNC F4;
      F1 = FLOAT R0 BY R14;
      COMP(F4, F1);
      IF GE JUMP 0xbe8037;                   // -> wr_test122_else_140.
      F1 = F1 - F15;
.GLOBAL wr_test122_else_140.;
wr_test122_else_140.:
      F4 = F4 - F1;
.GLOBAL wr_test122_lookup_138.;
wr_test122_lookup_138.:
      R12 = 0x3;
      COMP(R8, R12);
      IF LT JUMP 0xbe806c;                   // -> wr_test122_low_141.
      IF EQ JUMP 0xbe8059;                   // -> wr_test122_half_144.
      R12 = 0x6;
      COMP(R8, R12);
      IF LT JUMP 0xbe8086;                   // -> wr_test122_sin_142.
      R12 = 0x6;
      COMP(R8, R12);
      IF NE JUMP 0xbe8053;                   // -> wr_test122_else_146.
      R6 = 0x3e800000;                  // 0.25
      JUMP 0xbe8056;                         // -> wr_test122_fi_147.
.GLOBAL wr_test122_else_146.;
wr_test122_else_146.:
      R6 = 0x3e000000;                  // 0.125
.GLOBAL wr_test122_fi_147.;
wr_test122_fi_147.:
      JUMP 0xbe805c;                         // -> wr_test122_pulse_145.
.GLOBAL wr_test122_half_144.;
wr_test122_half_144.:
      R6 = 0x3f000000;                  // 0.5
.GLOBAL wr_test122_pulse_145.;
wr_test122_pulse_145.:
      COMP(F4, F6);
      IF GE JUMP 0xbe8066;                   // -> wr_test122_else_148.
      R4 = 0x3f800000;                  // 1.0
      JUMP 0xbe8069;                         // -> wr_test122_fi_149.
.GLOBAL wr_test122_else_148.;
wr_test122_else_148.:
      R4 = -0x40800000;                 // -1.0
.GLOBAL wr_test122_fi_149.;
wr_test122_fi_149.:
      JUMP 0xbe80bb;                         // -> wr_test122_shape_143.
.GLOBAL wr_test122_low_141.;
wr_test122_low_141.:
      R8 = PASS R8;
      IF EQ JUMP 0xbe8086;                   // -> wr_test122_sin_142.
      R12 = 0x40000000;                 // 2.0
      F4 = F4 * F12;
      F4 = F4 - F15;
      R12 = 0x1;
      COMP(R8, R12);
      IF NE JUMP 0xbe8083;                   // -> wr_test122_else_150.
      F4 = ABS F4;
      R12 = 0x40000000;                 // 2.0
      F4 = F4 * F12;
      F4 = F15 - F4;
.GLOBAL wr_test122_else_150.;
wr_test122_else_150.:
      JUMP 0xbe80bb;                         // -> wr_test122_shape_143.
.GLOBAL wr_test122_sin_142.;
wr_test122_sin_142.:
      R12 = 0x43800000;                 // 256.0
      F4 = F4 * F12;
      F4 = MAX(F4, F14);
      R12 = 0x437fffbe;                 // 255.99899291992188
      F4 = MIN(F4, F12);
      R0 = TRUNC F4;
      F1 = FLOAT R0 BY R14;
      F1 = F4 - F1;
      R0 = LSHIFT R0 BY 2;
      R12 = 0x2e4b00;
      R0 = R12 + R0;
      I1 = R0;
      R2 = DM(0, I1);
      R3 = DM(1, I1);
      F3 = F3 - F2;
      F3 = F1 * F3;
      F4 = F2 + F3;
      R8 = PASS R8;
      IF EQ JUMP 0xbe80bb;                   // -> wr_test122_else_151.
      R12 = 0x4;
      COMP(R8, R12);
      IF NE JUMP 0xbe80b9;                   // -> wr_test122_else_152.
      F4 = MAX(F4, F14);
      JUMP 0xbe80bb;                         // -> wr_test122_fi_153.
.GLOBAL wr_test122_else_152.;
wr_test122_else_152.:
      F4 = ABS F4;
.GLOBAL wr_test122_fi_153.;
wr_test122_fi_153.:
.GLOBAL wr_test122_else_151.;
wr_test122_else_151.:
.GLOBAL wr_test122_shape_143.;
wr_test122_shape_143.:
.GLOBAL wr_test122_nextop_135.;
wr_test122_nextop_135.:
      R7 = DM(0x2e55bc);
      COMP(R7, R15), R5 = DM(21, I3);
      DM(21, I3) = R4;
      IF EQ JUMP 0xbe80d1;                   // -> wr_test122_flat_154.
      F4 = F4 * F7, R7 = DM(22, I5);
      F5 = F5 * F7, R6 = DM(25, I3);
      F4 = F4 + F5, R7 = DM(23, I5);
      F6 = F6 * F7;
      F4 = F4 + F6;
.GLOBAL wr_test122_flat_154.;
wr_test122_flat_154.:
      DM(25, I3) = R4;
      R0 = DM(-14, I3);
      R0 = PASS R0, R5 = DM(-15, I3);
      IF NE JUMP 0xbe80f7;                   // -> wr_test122_dec_155.
      R0 = DM(-13, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbe80e7;                   // -> wr_test122_else_157.
      R0 = R0 - 1;
      DM(-13, I3) = R0;
      JUMP 0xbe80f4;                         // -> wr_test122_fi_158.
.GLOBAL wr_test122_else_157.;
wr_test122_else_157.:
      R6 = DM(0x2e551c);
      F5 = F5 + F6;
      COMP(F5, F15);
      IF LT JUMP 0xbe80f4;                   // -> wr_test122_else_159.
      R5 = 0x3f800000;                  // 1.0
      DM(-14, I3) = R5;
.GLOBAL wr_test122_else_159.;
wr_test122_else_159.:
.GLOBAL wr_test122_fi_158.;
wr_test122_fi_158.:
      JUMP 0xbe8103;                         // -> wr_test122_ad_156.
.GLOBAL wr_test122_dec_155.;
wr_test122_dec_155.:
      R6 = DM(0x2e552c);
      F6 = F6 - F5, R7 = DM(-18, I5);
      F6 = F6 * F7;
      F5 = F5 + F6, R6 = DM(-16, I5);
      F5 = MAX(F5, F6);
.GLOBAL wr_test122_ad_156.;
wr_test122_ad_156.:
      F3 = F15 - F5, R7 = DM(1, I3);
      R6 = DM(0x2e5538);
      COMP(R6, R7), DM(-15, I3) = R5;
      IF EQ JUMP 0xbe8118;                   // -> wr_test122_level_160.
      F6 = F6 - F7;
      R12 = 0x3c2aaaab;                 // 0.010416666977107525
      F6 = CLIP F6 BY F12;
      F7 = F7 + F6;
      DM(1, I3) = R7;
.GLOBAL wr_test122_level_160.;
wr_test122_level_160.:
      F6 = F3 * F7;
      F5 = F5 + F6, R12 = DM(-14, I5);
      F5 = F5 * F12;
      F4 = F4 * F5;
      R6 = DM(0x2e54b4);
      F4 = F4 * F6, DM(-17, I3) = R4;
      F10 = F10 + F4, R2 = DM(-24, I3);
      R6 = DM(0x2e54f0);
      F6 = F2 + F6, R8 = DM(10, I5);
      COMP(F6, F15);
      IF GE F6 = F6 - F15;
      R12 = 0x8;
      COMP(R8, R12), DM(-24, I3) = R6;
      IF LT JUMP 0xbe818f;                   // -> wr_test122_tonal_161.
      R5 = DM(-23, I3);
      DM(-22, I3) = R5;
      R4 = DM(4, I3);
      R5 = LSHIFT R4 BY 13;
      R4 = R4 XOR R5;
      R5 = LSHIFT R4 BY -17;
      R4 = R4 XOR R5;
      R5 = LSHIFT R4 BY 5;
      R4 = R4 XOR R5;
      R12 = -0x1f;
      F0 = FLOAT R4 BY R12, DM(4, I3) = R4;
      F4 = PASS F0;
      R12 = 0x9;
      COMP(R8, R12);
      IF NE JUMP 0xbe818c;                   // -> wr_test122_else_163.
      R12 = 0x2e5260;
      I1 = R12;
      R5 = DM(0, I1);
      F7 = F0 * F5, R5 = DM(1, I1);
      R1 = DM(8, I3);
      F1 = F1 * F5, R5 = DM(2, I1);
      F6 = F0 * F5, R5 = DM(3, I1);
      F2 = F1 + F6, R1 = DM(9, I3);
      F7 = F7 + F2, DM(8, I3) = R2;
      F1 = F1 * F5, R5 = DM(4, I1);
      F6 = F0 * F5, R5 = DM(5, I1);
      F2 = F1 + F6, R1 = DM(10, I3);
      F7 = F7 + F2, DM(9, I3) = R2;
      F1 = F1 * F5, R5 = DM(6, I1);
      F6 = F0 * F5, R5 = DM(7, I1);
      F2 = F1 + F6;
      F7 = F7 + F2, DM(10, I3) = R2;
      F4 = F7 * F5;
      F4 = CLIP F4 BY F15;
.GLOBAL wr_test122_else_163.;
wr_test122_else_163.:
      JUMP 0xbe8251;                         // -> wr_test122_nextop_162.
.GLOBAL wr_test122_tonal_161.;
wr_test122_tonal_161.:
      R0 = DM(0x2e550c);
      R1 = R0 OR R11;
      IF NE JUMP 0xbe81a5;                   // -> wr_test122_modulated_164.
      R5 = DM(-23, I3);
      DM(-22, I3) = R5;
      F4 = PASS F2;
      COMP(F4, F15);
      IF LT JUMP 0xbe81a2;                   // -> wr_test122_else_166.
      F4 = F4 - F15;
.GLOBAL wr_test122_else_166.;
wr_test122_else_166.:
      JUMP 0xbe81ce;                         // -> wr_test122_lookup_165.
.GLOBAL wr_test122_modulated_164.;
wr_test122_modulated_164.:
      R5 = DM(-17, I3);
      R6 = DM(0x2e54c0);
      F4 = F5 * F6, R5 = DM(-11, I3);
      R6 = DM(0x2e54c4);
      F5 = F5 * F6;
      F4 = F4 + F5, R5 = DM(-5, I3);
      R6 = DM(0x2e54c8);
      F5 = F5 * F6;
      F4 = F4 + F5;
      F4 = F4 * F11, R5 = DM(-23, I3);
      R6 = DM(-22, I3);
      F5 = F5 + F6, DM(-22, I3) = R5;
      F5 = F5 * F0;
      F4 = F4 + F5;
      F4 = F4 + F2;
      R0 = TRUNC F4;
      F1 = FLOAT R0 BY R14;
      COMP(F4, F1);
      IF GE JUMP 0xbe81cd;                   // -> wr_test122_else_167.
      F1 = F1 - F15;
.GLOBAL wr_test122_else_167.;
wr_test122_else_167.:
      F4 = F4 - F1;
.GLOBAL wr_test122_lookup_165.;
wr_test122_lookup_165.:
      R12 = 0x3;
      COMP(R8, R12);
      IF LT JUMP 0xbe8202;                   // -> wr_test122_low_168.
      IF EQ JUMP 0xbe81ef;                   // -> wr_test122_half_171.
      R12 = 0x6;
      COMP(R8, R12);
      IF LT JUMP 0xbe821c;                   // -> wr_test122_sin_169.
      R12 = 0x6;
      COMP(R8, R12);
      IF NE JUMP 0xbe81e9;                   // -> wr_test122_else_173.
      R6 = 0x3e800000;                  // 0.25
      JUMP 0xbe81ec;                         // -> wr_test122_fi_174.
.GLOBAL wr_test122_else_173.;
wr_test122_else_173.:
      R6 = 0x3e000000;                  // 0.125
.GLOBAL wr_test122_fi_174.;
wr_test122_fi_174.:
      JUMP 0xbe81f2;                         // -> wr_test122_pulse_172.
.GLOBAL wr_test122_half_171.;
wr_test122_half_171.:
      R6 = 0x3f000000;                  // 0.5
.GLOBAL wr_test122_pulse_172.;
wr_test122_pulse_172.:
      COMP(F4, F6);
      IF GE JUMP 0xbe81fc;                   // -> wr_test122_else_175.
      R4 = 0x3f800000;                  // 1.0
      JUMP 0xbe81ff;                         // -> wr_test122_fi_176.
.GLOBAL wr_test122_else_175.;
wr_test122_else_175.:
      R4 = -0x40800000;                 // -1.0
.GLOBAL wr_test122_fi_176.;
wr_test122_fi_176.:
      JUMP 0xbe8251;                         // -> wr_test122_shape_170.
.GLOBAL wr_test122_low_168.;
wr_test122_low_168.:
      R8 = PASS R8;
      IF EQ JUMP 0xbe821c;                   // -> wr_test122_sin_169.
      R12 = 0x40000000;                 // 2.0
      F4 = F4 * F12;
      F4 = F4 - F15;
      R12 = 0x1;
      COMP(R8, R12);
      IF NE JUMP 0xbe8219;                   // -> wr_test122_else_177.
      F4 = ABS F4;
      R12 = 0x40000000;                 // 2.0
      F4 = F4 * F12;
      F4 = F15 - F4;
.GLOBAL wr_test122_else_177.;
wr_test122_else_177.:
      JUMP 0xbe8251;                         // -> wr_test122_shape_170.
.GLOBAL wr_test122_sin_169.;
wr_test122_sin_169.:
      R12 = 0x43800000;                 // 256.0
      F4 = F4 * F12;
      F4 = MAX(F4, F14);
      R12 = 0x437fffbe;                 // 255.99899291992188
      F4 = MIN(F4, F12);
      R0 = TRUNC F4;
      F1 = FLOAT R0 BY R14;
      F1 = F4 - F1;
      R0 = LSHIFT R0 BY 2;
      R12 = 0x2e4b00;
      R0 = R12 + R0;
      I1 = R0;
      R2 = DM(0, I1);
      R3 = DM(1, I1);
      F3 = F3 - F2;
      F3 = F1 * F3;
      F4 = F2 + F3;
      R8 = PASS R8;
      IF EQ JUMP 0xbe8251;                   // -> wr_test122_else_178.
      R12 = 0x4;
      COMP(R8, R12);
      IF NE JUMP 0xbe824f;                   // -> wr_test122_else_179.
      F4 = MAX(F4, F14);
      JUMP 0xbe8251;                         // -> wr_test122_fi_180.
.GLOBAL wr_test122_else_179.;
wr_test122_else_179.:
      F4 = ABS F4;
.GLOBAL wr_test122_fi_180.;
wr_test122_fi_180.:
.GLOBAL wr_test122_else_178.;
wr_test122_else_178.:
.GLOBAL wr_test122_shape_170.;
wr_test122_shape_170.:
.GLOBAL wr_test122_nextop_162.;
wr_test122_nextop_162.:
      R7 = DM(0x2e55b0);
      COMP(R7, R15), R5 = DM(20, I3);
      DM(20, I3) = R4;
      IF EQ JUMP 0xbe8267;                   // -> wr_test122_flat_181.
      F4 = F4 * F7, R7 = DM(19, I5);
      F5 = F5 * F7, R6 = DM(24, I3);
      F4 = F4 + F5, R7 = DM(20, I5);
      F6 = F6 * F7;
      F4 = F4 + F6;
.GLOBAL wr_test122_flat_181.;
wr_test122_flat_181.:
      DM(24, I3) = R4;
      R0 = DM(-20, I3);
      R0 = PASS R0, R5 = DM(-21, I3);
      IF NE JUMP 0xbe828d;                   // -> wr_test122_dec_182.
      R0 = DM(-19, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbe827d;                   // -> wr_test122_else_184.
      R0 = R0 - 1;
      DM(-19, I3) = R0;
      JUMP 0xbe828a;                         // -> wr_test122_fi_185.
.GLOBAL wr_test122_else_184.;
wr_test122_else_184.:
      R6 = DM(0x2e54f4);
      F5 = F5 + F6;
      COMP(F5, F15);
      IF LT JUMP 0xbe828a;                   // -> wr_test122_else_186.
      R5 = 0x3f800000;                  // 1.0
      DM(-20, I3) = R5;
.GLOBAL wr_test122_else_186.;
wr_test122_else_186.:
.GLOBAL wr_test122_fi_185.;
wr_test122_fi_185.:
      JUMP 0xbe8299;                         // -> wr_test122_ad_183.
.GLOBAL wr_test122_dec_182.;
wr_test122_dec_182.:
      R6 = DM(0x2e5504);
      F6 = F6 - F5, R7 = DM(-28, I5);
      F6 = F6 * F7;
      F5 = F5 + F6, R6 = DM(-26, I5);
      F5 = MAX(F5, F6);
.GLOBAL wr_test122_ad_183.;
wr_test122_ad_183.:
      F3 = F15 - F5, R7 = DM(0, I3);
      R6 = DM(0x2e5510);
      COMP(R6, R7), DM(-21, I3) = R5;
      IF EQ JUMP 0xbe82ae;                   // -> wr_test122_level_187.
      F6 = F6 - F7;
      R12 = 0x3c2aaaab;                 // 0.010416666977107525
      F6 = CLIP F6 BY F12;
      F7 = F7 + F6;
      DM(0, I3) = R7;
.GLOBAL wr_test122_level_187.;
wr_test122_level_187.:
      F6 = F3 * F7;
      F5 = F5 + F6, R12 = DM(-24, I5);
      F5 = F5 * F12;
      F4 = F4 * F5;
      R6 = DM(0x2e54b0);
      F4 = F4 * F6, DM(-23, I3) = R4;
      F10 = F10 + F4;
      R12 = 0x3eff64c1;                 // 0.4988155663013458
      F10 = F10 * F12;
      R13 = PASS R13;
      IF EQ R10 = R10 - R10;
      DM(I4, M6) = F10;
      R9 = R9 - 1;
      IF NE JUMP 0xbe7c89;                   // -> wr_test122_loop_79.
.GLOBAL wr_test122_fi_78.;
wr_test122_fi_78.:
      R0 = I3;
      R12 = 0x60;
      R0 = R0 - R12;
      I3 = R0;

      JUMP 0xbe849d;
      R12 = DM(0x2dde9c);
.wr_a..end:
      .type wr_a.,STT_FUNC;
