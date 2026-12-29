.SECTION/PM seg_pmco;
.GLOBAL wr_a.;
wr_a.:
      R0 = DM(0x2ddfa8);
      I4 = R0;
      R9 = 0x0;
      R0 = DM(0x2e5590);
      R9 = R9 OR R0;
      R0 = DM(0x2e5510);
      R1 = DM(24, I3);
      R0 = R0 - R1;
      R9 = R9 OR R0;
      R0 = DM(0x2e5594);
      R9 = R9 OR R0;
      R0 = DM(0x2e5538);
      R1 = DM(25, I3);
      R0 = R0 - R1;
      R9 = R9 OR R0;
      R0 = DM(0x2e5598);
      R9 = R9 OR R0;
      R0 = DM(0x2e5560);
      R1 = DM(26, I3);
      R0 = R0 - R1;
      R9 = R9 OR R0;
      R0 = DM(0x2e559c);
      R9 = R9 OR R0;
      R0 = DM(0x2e5588);
      R1 = DM(27, I3);
      R0 = R0 - R1;
      R9 = R9 OR R0;
      R11 = DM(0x2e54a4);
      R13 = DM(31, I3);
      R15 = 0x3f800000;                 // 1.0
      R9 = PASS R9;
      IF NE JUMP 0xbe7c62;                   // -> wr_test122_else_1.
      R8 = 0x0;
      R0 = DM(0x2e5400);
      R0 = PASS R0;
      IF NE JUMP 0xbe7952;                   // -> wr_test122_else_2.
      R9 = 0x20;
.GLOBAL wr_test122_loop_3.;
wr_test122_loop_3.:
      R2 = DM(18, I3);
      R6 = DM(0x2e5568);
      F6 = F2 + F6;
      COMP(F6, F15);
      IF LT JUMP 0xbe76a7;                   // -> wr_test122_else_4.
      F6 = F6 - F15;
.GLOBAL wr_test122_else_4.;
wr_test122_else_4.:
      DM(18, I3) = R6;
      R14 = DM(0x2e5580);
      R14 = PASS R14;
      IF NE JUMP 0xbe76b9;                   // -> wr_test122_else_5.
      R5 = DM(19, I3);
      DM(20, I3) = R5;
      R4 = 0x0;                         // 0.0
      JUMP 0xbe76f5;                         // -> wr_test122_fi_6.
.GLOBAL wr_test122_else_5.;
wr_test122_else_5.:
      R4 = 0x0;                         // 0.0
      R5 = DM(19, I3);
      R6 = DM(20, I3);
      DM(20, I3) = R5;
      F5 = F5 + F6, R6 = DM(7, I5);
      F5 = F5 * F6;
      F4 = F4 + F5;
      F4 = F4 + F2;
      R0 = TRUNC F4;
      F1 = FLOAT R0 BY R8;
      COMP(F4, F1);
      IF GE JUMP 0xbe76d0;                   // -> wr_test122_else_7.
      F1 = F1 - F15;
.GLOBAL wr_test122_else_7.;
wr_test122_else_7.:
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
.GLOBAL wr_test122_fi_6.;
wr_test122_fi_6.:
      R5 = DM(47, I3);
      DM(47, I3) = R4;
      R7 = DM(0x2e55d4);
      COMP(R7, R15);
      IF EQ JUMP 0xbe770b;                   // -> wr_test122_else_8.
      F4 = F4 * F7, R7 = DM(28, I5);
      F5 = F5 * F7;
      R6 = DM(51, I3);
      F4 = F4 + F5, R7 = DM(29, I5);
      F6 = F6 * F7;
      F4 = F4 + F6;
.GLOBAL wr_test122_else_8.;
wr_test122_else_8.:
      DM(51, I3) = R4;
      R5 = DM(21, I3);
      R0 = DM(22, I3);
      R0 = PASS R0;
      IF NE JUMP 0xbe7731;                   // -> wr_test122_else_9.
      R0 = DM(23, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbe7721;                   // -> wr_test122_else_10.
      R0 = R0 - 1;
      DM(23, I3) = R0;
      JUMP 0xbe772e;                         // -> wr_test122_fi_11.
.GLOBAL wr_test122_else_10.;
wr_test122_else_10.:
      R6 = DM(0x2e556c);
      F5 = F5 + F6;
      COMP(F5, F15);
      IF LT JUMP 0xbe772e;                   // -> wr_test122_else_12.
      R5 = 0x3f800000;                  // 1.0
      DM(22, I3) = R5;
.GLOBAL wr_test122_else_12.;
wr_test122_else_12.:
.GLOBAL wr_test122_fi_11.;
wr_test122_fi_11.:
      JUMP 0xbe773d;                         // -> wr_test122_fi_13.
.GLOBAL wr_test122_else_9.;
wr_test122_else_9.:
      R6 = DM(0x2e557c);
      F6 = F6 - F5, R7 = DM(2, I5);
      F6 = F6 * F7;
      F5 = F5 + F6, R6 = DM(4, I5);
      F5 = MAX(F5, F6);
.GLOBAL wr_test122_fi_13.;
wr_test122_fi_13.:
      DM(21, I3) = R5;
      F5 = F5 * F14;
      F4 = F4 * F5;
      DM(19, I3) = R4;
      R2 = DM(12, I3);
      R6 = DM(0x2e5540);
      F6 = F2 + F6;
      COMP(F6, F15);
      IF LT JUMP 0xbe774f;                   // -> wr_test122_else_14.
      F6 = F6 - F15;
.GLOBAL wr_test122_else_14.;
wr_test122_else_14.:
      DM(12, I3) = R6;
      R14 = DM(0x2e5558);
      R14 = PASS R14;
      IF NE JUMP 0xbe7761;                   // -> wr_test122_else_15.
      R5 = DM(13, I3);
      DM(14, I3) = R5;
      R4 = 0x0;                         // 0.0
      JUMP 0xbe779c;                         // -> wr_test122_fi_16.
.GLOBAL wr_test122_else_15.;
wr_test122_else_15.:
      F4 = F4 * F11, R5 = DM(13, I3);
      R6 = DM(14, I3);
      DM(14, I3) = R5;
      F5 = F5 + F6, R6 = DM(-3, I5);
      F5 = F5 * F6;
      F4 = F4 + F5;
      F4 = F4 + F2;
      R0 = TRUNC F4;
      F1 = FLOAT R0 BY R8;
      COMP(F4, F1);
      IF GE JUMP 0xbe7777;                   // -> wr_test122_else_17.
      F1 = F1 - F15;
.GLOBAL wr_test122_else_17.;
wr_test122_else_17.:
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
.GLOBAL wr_test122_fi_16.;
wr_test122_fi_16.:
      R5 = DM(46, I3);
      DM(46, I3) = R4;
      R7 = DM(0x2e55c8);
      COMP(R7, R15);
      IF EQ JUMP 0xbe77b2;                   // -> wr_test122_else_18.
      F4 = F4 * F7, R7 = DM(25, I5);
      F5 = F5 * F7;
      R6 = DM(50, I3);
      F4 = F4 + F5, R7 = DM(26, I5);
      F6 = F6 * F7;
      F4 = F4 + F6;
.GLOBAL wr_test122_else_18.;
wr_test122_else_18.:
      DM(50, I3) = R4;
      R5 = DM(15, I3);
      R0 = DM(16, I3);
      R0 = PASS R0;
      IF NE JUMP 0xbe77d8;                   // -> wr_test122_else_19.
      R0 = DM(17, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbe77c8;                   // -> wr_test122_else_20.
      R0 = R0 - 1;
      DM(17, I3) = R0;
      JUMP 0xbe77d5;                         // -> wr_test122_fi_21.
.GLOBAL wr_test122_else_20.;
wr_test122_else_20.:
      R6 = DM(0x2e5544);
      F5 = F5 + F6;
      COMP(F5, F15);
      IF LT JUMP 0xbe77d5;                   // -> wr_test122_else_22.
      R5 = 0x3f800000;                  // 1.0
      DM(16, I3) = R5;
.GLOBAL wr_test122_else_22.;
wr_test122_else_22.:
.GLOBAL wr_test122_fi_21.;
wr_test122_fi_21.:
      JUMP 0xbe77e4;                         // -> wr_test122_fi_23.
.GLOBAL wr_test122_else_19.;
wr_test122_else_19.:
      R6 = DM(0x2e5554);
      F6 = F6 - F5, R7 = DM(-8, I5);
      F6 = F6 * F7;
      F5 = F5 + F6, R6 = DM(-6, I5);
      F5 = MAX(F5, F6);
.GLOBAL wr_test122_fi_23.;
wr_test122_fi_23.:
      DM(15, I3) = R5;
      F5 = F5 * F14;
      F4 = F4 * F5;
      DM(13, I3) = R4;
      R2 = DM(6, I3);
      R6 = DM(0x2e5518);
      F6 = F2 + F6;
      COMP(F6, F15);
      IF LT JUMP 0xbe77f6;                   // -> wr_test122_else_24.
      F6 = F6 - F15;
.GLOBAL wr_test122_else_24.;
wr_test122_else_24.:
      DM(6, I3) = R6;
      R14 = DM(0x2e5530);
      R14 = PASS R14;
      IF NE JUMP 0xbe7808;                   // -> wr_test122_else_25.
      R5 = DM(7, I3);
      DM(8, I3) = R5;
      R4 = 0x0;                         // 0.0
      JUMP 0xbe7843;                         // -> wr_test122_fi_26.
.GLOBAL wr_test122_else_25.;
wr_test122_else_25.:
      F4 = F4 * F11, R5 = DM(7, I3);
      R6 = DM(8, I3);
      DM(8, I3) = R5;
      F5 = F5 + F6, R6 = DM(-13, I5);
      F5 = F5 * F6;
      F4 = F4 + F5;
      F4 = F4 + F2;
      R0 = TRUNC F4;
      F1 = FLOAT R0 BY R8;
      COMP(F4, F1);
      IF GE JUMP 0xbe781e;                   // -> wr_test122_else_27.
      F1 = F1 - F15;
.GLOBAL wr_test122_else_27.;
wr_test122_else_27.:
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
.GLOBAL wr_test122_fi_26.;
wr_test122_fi_26.:
      R5 = DM(45, I3);
      DM(45, I3) = R4;
      R7 = DM(0x2e55bc);
      COMP(R7, R15);
      IF EQ JUMP 0xbe7859;                   // -> wr_test122_else_28.
      F4 = F4 * F7, R7 = DM(22, I5);
      F5 = F5 * F7;
      R6 = DM(49, I3);
      F4 = F4 + F5, R7 = DM(23, I5);
      F6 = F6 * F7;
      F4 = F4 + F6;
.GLOBAL wr_test122_else_28.;
wr_test122_else_28.:
      DM(49, I3) = R4;
      R5 = DM(9, I3);
      R0 = DM(10, I3);
      R0 = PASS R0;
      IF NE JUMP 0xbe787f;                   // -> wr_test122_else_29.
      R0 = DM(11, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbe786f;                   // -> wr_test122_else_30.
      R0 = R0 - 1;
      DM(11, I3) = R0;
      JUMP 0xbe787c;                         // -> wr_test122_fi_31.
.GLOBAL wr_test122_else_30.;
wr_test122_else_30.:
      R6 = DM(0x2e551c);
      F5 = F5 + F6;
      COMP(F5, F15);
      IF LT JUMP 0xbe787c;                   // -> wr_test122_else_32.
      R5 = 0x3f800000;                  // 1.0
      DM(10, I3) = R5;
.GLOBAL wr_test122_else_32.;
wr_test122_else_32.:
.GLOBAL wr_test122_fi_31.;
wr_test122_fi_31.:
      JUMP 0xbe788b;                         // -> wr_test122_fi_33.
.GLOBAL wr_test122_else_29.;
wr_test122_else_29.:
      R6 = DM(0x2e552c);
      F6 = F6 - F5, R7 = DM(-18, I5);
      F6 = F6 * F7;
      F5 = F5 + F6, R6 = DM(-16, I5);
      F5 = MAX(F5, F6);
.GLOBAL wr_test122_fi_33.;
wr_test122_fi_33.:
      DM(9, I3) = R5;
      F5 = F5 * F14;
      F4 = F4 * F5;
      DM(7, I3) = R4;
      R2 = DM(0, I3);
      R6 = DM(0x2e54f0);
      F6 = F2 + F6;
      COMP(F6, F15);
      IF LT JUMP 0xbe789d;                   // -> wr_test122_else_34.
      F6 = F6 - F15;
.GLOBAL wr_test122_else_34.;
wr_test122_else_34.:
      DM(0, I3) = R6;
      R14 = DM(0x2e5508);
      R14 = PASS R14;
      IF NE JUMP 0xbe78af;                   // -> wr_test122_else_35.
      R5 = DM(1, I3);
      DM(2, I3) = R5;
      R4 = 0x0;                         // 0.0
      JUMP 0xbe78ea;                         // -> wr_test122_fi_36.
.GLOBAL wr_test122_else_35.;
wr_test122_else_35.:
      F4 = F4 * F11, R5 = DM(1, I3);
      R6 = DM(2, I3);
      DM(2, I3) = R5;
      F5 = F5 + F6, R6 = DM(-23, I5);
      F5 = F5 * F6;
      F4 = F4 + F5;
      F4 = F4 + F2;
      R0 = TRUNC F4;
      F1 = FLOAT R0 BY R8;
      COMP(F4, F1);
      IF GE JUMP 0xbe78c5;                   // -> wr_test122_else_37.
      F1 = F1 - F15;
.GLOBAL wr_test122_else_37.;
wr_test122_else_37.:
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
.GLOBAL wr_test122_fi_36.;
wr_test122_fi_36.:
      R5 = DM(44, I3);
      DM(44, I3) = R4;
      R7 = DM(0x2e55b0);
      COMP(R7, R15);
      IF EQ JUMP 0xbe7900;                   // -> wr_test122_else_38.
      F4 = F4 * F7, R7 = DM(19, I5);
      F5 = F5 * F7;
      R6 = DM(48, I3);
      F4 = F4 + F5, R7 = DM(20, I5);
      F6 = F6 * F7;
      F4 = F4 + F6;
.GLOBAL wr_test122_else_38.;
wr_test122_else_38.:
      DM(48, I3) = R4;
      R5 = DM(3, I3);
      R0 = DM(4, I3);
      R0 = PASS R0;
      IF NE JUMP 0xbe7926;                   // -> wr_test122_else_39.
      R0 = DM(5, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbe7916;                   // -> wr_test122_else_40.
      R0 = R0 - 1;
      DM(5, I3) = R0;
      JUMP 0xbe7923;                         // -> wr_test122_fi_41.
.GLOBAL wr_test122_else_40.;
wr_test122_else_40.:
      R6 = DM(0x2e54f4);
      F5 = F5 + F6;
      COMP(F5, F15);
      IF LT JUMP 0xbe7923;                   // -> wr_test122_else_42.
      R5 = 0x3f800000;                  // 1.0
      DM(4, I3) = R5;
.GLOBAL wr_test122_else_42.;
wr_test122_else_42.:
.GLOBAL wr_test122_fi_41.;
wr_test122_fi_41.:
      JUMP 0xbe7932;                         // -> wr_test122_fi_43.
.GLOBAL wr_test122_else_39.;
wr_test122_else_39.:
      R6 = DM(0x2e5504);
      F6 = F6 - F5, R7 = DM(-28, I5);
      F6 = F6 * F7;
      F5 = F5 + F6, R6 = DM(-26, I5);
      F5 = MAX(F5, F6);
.GLOBAL wr_test122_fi_43.;
wr_test122_fi_43.:
      DM(3, I3) = R5;
      R7 = DM(24, I3);
      F6 = F15 - F5;
      F6 = F6 * F7;
      F5 = F5 + F6;
      F5 = F5 * F14;
      F4 = F4 * F5;
      DM(1, I3) = R4;
      F10 = PASS F4;
      R12 = 0x3eff64c1;                 // 0.4988155663013458
      F10 = F10 * F12;
      R13 = PASS R13;
      IF NE JUMP 0xbe794a;                   // -> wr_test122_else_44.
      R10 = 0x0;                        // 0.0
.GLOBAL wr_test122_else_44.;
wr_test122_else_44.:
      DM(I4, M6) = F10;
      R9 = R9 - 1;
      IF NE JUMP 0xbe769b;                   // -> wr_test122_loop_3.
      JUMP 0xbe7c5f;                         // -> wr_test122_fi_45.
.GLOBAL wr_test122_else_2.;
wr_test122_else_2.:
      R9 = 0x20;
.GLOBAL wr_test122_loop_46.;
wr_test122_loop_46.:
      R10 = 0x0;                        // 0.0
      R2 = DM(18, I3);
      R6 = DM(0x2e5568);
      F6 = F2 + F6;
      COMP(F6, F15);
      IF LT JUMP 0xbe7962;                   // -> wr_test122_else_47.
      F6 = F6 - F15;
.GLOBAL wr_test122_else_47.;
wr_test122_else_47.:
      DM(18, I3) = R6;
      R14 = DM(0x2e5580);
      R14 = PASS R14;
      IF NE JUMP 0xbe7974;                   // -> wr_test122_else_48.
      R5 = DM(19, I3);
      DM(20, I3) = R5;
      R4 = 0x0;                         // 0.0
      JUMP 0xbe79b1;                         // -> wr_test122_fi_49.
.GLOBAL wr_test122_else_48.;
wr_test122_else_48.:
      R4 = 0x0;                         // 0.0
      F4 = F4 * F11, R5 = DM(19, I3);
      R6 = DM(20, I3);
      DM(20, I3) = R5;
      F5 = F5 + F6, R6 = DM(7, I5);
      F5 = F5 * F6;
      F4 = F4 + F5;
      F4 = F4 + F2;
      R0 = TRUNC F4;
      F1 = FLOAT R0 BY R8;
      COMP(F4, F1);
      IF GE JUMP 0xbe798c;                   // -> wr_test122_else_50.
      F1 = F1 - F15;
.GLOBAL wr_test122_else_50.;
wr_test122_else_50.:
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
.GLOBAL wr_test122_fi_49.;
wr_test122_fi_49.:
      R5 = DM(47, I3);
      DM(47, I3) = R4;
      R7 = DM(0x2e55d4);
      COMP(R7, R15);
      IF EQ JUMP 0xbe79c7;                   // -> wr_test122_else_51.
      F4 = F4 * F7, R7 = DM(28, I5);
      F5 = F5 * F7;
      R6 = DM(51, I3);
      F4 = F4 + F5, R7 = DM(29, I5);
      F6 = F6 * F7;
      F4 = F4 + F6;
.GLOBAL wr_test122_else_51.;
wr_test122_else_51.:
      DM(51, I3) = R4;
      R5 = DM(21, I3);
      R0 = DM(22, I3);
      R0 = PASS R0;
      IF NE JUMP 0xbe79ed;                   // -> wr_test122_else_52.
      R0 = DM(23, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbe79dd;                   // -> wr_test122_else_53.
      R0 = R0 - 1;
      DM(23, I3) = R0;
      JUMP 0xbe79ea;                         // -> wr_test122_fi_54.
.GLOBAL wr_test122_else_53.;
wr_test122_else_53.:
      R6 = DM(0x2e556c);
      F5 = F5 + F6;
      COMP(F5, F15);
      IF LT JUMP 0xbe79ea;                   // -> wr_test122_else_55.
      R5 = 0x3f800000;                  // 1.0
      DM(22, I3) = R5;
.GLOBAL wr_test122_else_55.;
wr_test122_else_55.:
.GLOBAL wr_test122_fi_54.;
wr_test122_fi_54.:
      JUMP 0xbe79f9;                         // -> wr_test122_fi_56.
.GLOBAL wr_test122_else_52.;
wr_test122_else_52.:
      R6 = DM(0x2e557c);
      F6 = F6 - F5, R7 = DM(2, I5);
      F6 = F6 * F7;
      F5 = F5 + F6, R6 = DM(4, I5);
      F5 = MAX(F5, F6);
.GLOBAL wr_test122_fi_56.;
wr_test122_fi_56.:
      DM(21, I3) = R5;
      R7 = DM(27, I3);
      F6 = F15 - F5;
      F6 = F6 * F7;
      F5 = F5 + F6;
      F5 = F5 * F14;
      F4 = F4 * F5;
      DM(19, I3) = R4;
      R6 = DM(0x2e54bc);
      F4 = F4 * F6;
      F10 = F10 + F4, R2 = DM(12, I3);
      R6 = DM(0x2e5540);
      F6 = F2 + F6;
      COMP(F6, F15);
      IF LT JUMP 0xbe7a16;                   // -> wr_test122_else_57.
      F6 = F6 - F15;
.GLOBAL wr_test122_else_57.;
wr_test122_else_57.:
      DM(12, I3) = R6;
      R14 = DM(0x2e5558);
      R14 = PASS R14;
      IF NE JUMP 0xbe7a28;                   // -> wr_test122_else_58.
      R5 = DM(13, I3);
      DM(14, I3) = R5;
      R4 = 0x0;                         // 0.0
      JUMP 0xbe7a6c;                         // -> wr_test122_fi_59.
.GLOBAL wr_test122_else_58.;
wr_test122_else_58.:
      R4 = 0x0;                         // 0.0
      R5 = DM(19, I3);
      R6 = DM(0x2e54e0);
      F5 = F5 * F6;
      F4 = F4 + F5;
      F4 = F4 * F11, R5 = DM(13, I3);
      R6 = DM(14, I3);
      DM(14, I3) = R5;
      F5 = F5 + F6, R6 = DM(-3, I5);
      F5 = F5 * F6;
      F4 = F4 + F5;
      F4 = F4 + F2;
      R0 = TRUNC F4;
      F1 = FLOAT R0 BY R8;
      COMP(F4, F1);
      IF GE JUMP 0xbe7a47;                   // -> wr_test122_else_60.
      F1 = F1 - F15;
.GLOBAL wr_test122_else_60.;
wr_test122_else_60.:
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
.GLOBAL wr_test122_fi_59.;
wr_test122_fi_59.:
      R5 = DM(46, I3);
      DM(46, I3) = R4;
      R7 = DM(0x2e55c8);
      COMP(R7, R15);
      IF EQ JUMP 0xbe7a82;                   // -> wr_test122_else_61.
      F4 = F4 * F7, R7 = DM(25, I5);
      F5 = F5 * F7;
      R6 = DM(50, I3);
      F4 = F4 + F5, R7 = DM(26, I5);
      F6 = F6 * F7;
      F4 = F4 + F6;
.GLOBAL wr_test122_else_61.;
wr_test122_else_61.:
      DM(50, I3) = R4;
      R5 = DM(15, I3);
      R0 = DM(16, I3);
      R0 = PASS R0;
      IF NE JUMP 0xbe7aa8;                   // -> wr_test122_else_62.
      R0 = DM(17, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbe7a98;                   // -> wr_test122_else_63.
      R0 = R0 - 1;
      DM(17, I3) = R0;
      JUMP 0xbe7aa5;                         // -> wr_test122_fi_64.
.GLOBAL wr_test122_else_63.;
wr_test122_else_63.:
      R6 = DM(0x2e5544);
      F5 = F5 + F6;
      COMP(F5, F15);
      IF LT JUMP 0xbe7aa5;                   // -> wr_test122_else_65.
      R5 = 0x3f800000;                  // 1.0
      DM(16, I3) = R5;
.GLOBAL wr_test122_else_65.;
wr_test122_else_65.:
.GLOBAL wr_test122_fi_64.;
wr_test122_fi_64.:
      JUMP 0xbe7ab4;                         // -> wr_test122_fi_66.
.GLOBAL wr_test122_else_62.;
wr_test122_else_62.:
      R6 = DM(0x2e5554);
      F6 = F6 - F5, R7 = DM(-8, I5);
      F6 = F6 * F7;
      F5 = F5 + F6, R6 = DM(-6, I5);
      F5 = MAX(F5, F6);
.GLOBAL wr_test122_fi_66.;
wr_test122_fi_66.:
      DM(15, I3) = R5;
      R7 = DM(26, I3);
      F6 = F15 - F5;
      F6 = F6 * F7;
      F5 = F5 + F6;
      F5 = F5 * F14;
      F4 = F4 * F5;
      DM(13, I3) = R4;
      R6 = DM(0x2e54b8);
      F4 = F4 * F6;
      F10 = F10 + F4, R2 = DM(6, I3);
      R6 = DM(0x2e5518);
      F6 = F2 + F6;
      COMP(F6, F15);
      IF LT JUMP 0xbe7ad1;                   // -> wr_test122_else_67.
      F6 = F6 - F15;
.GLOBAL wr_test122_else_67.;
wr_test122_else_67.:
      DM(6, I3) = R6;
      R14 = DM(0x2e5530);
      R14 = PASS R14;
      IF NE JUMP 0xbe7ae3;                   // -> wr_test122_else_68.
      R5 = DM(7, I3);
      DM(8, I3) = R5;
      R4 = 0x0;                         // 0.0
      JUMP 0xbe7b2e;                         // -> wr_test122_fi_69.
.GLOBAL wr_test122_else_68.;
wr_test122_else_68.:
      R4 = 0x0;                         // 0.0
      R5 = DM(13, I3);
      R6 = DM(0x2e54d0);
      F5 = F5 * F6;
      F4 = F4 + F5, R5 = DM(19, I3);
      R6 = DM(0x2e54d4);
      F5 = F5 * F6;
      F4 = F4 + F5;
      F4 = F4 * F11, R5 = DM(7, I3);
      R6 = DM(8, I3);
      DM(8, I3) = R5;
      F5 = F5 + F6, R6 = DM(-13, I5);
      F5 = F5 * F6;
      F4 = F4 + F5;
      F4 = F4 + F2;
      R0 = TRUNC F4;
      F1 = FLOAT R0 BY R8;
      COMP(F4, F1);
      IF GE JUMP 0xbe7b09;                   // -> wr_test122_else_70.
      F1 = F1 - F15;
.GLOBAL wr_test122_else_70.;
wr_test122_else_70.:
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
.GLOBAL wr_test122_fi_69.;
wr_test122_fi_69.:
      R5 = DM(45, I3);
      DM(45, I3) = R4;
      R7 = DM(0x2e55bc);
      COMP(R7, R15);
      IF EQ JUMP 0xbe7b44;                   // -> wr_test122_else_71.
      F4 = F4 * F7, R7 = DM(22, I5);
      F5 = F5 * F7;
      R6 = DM(49, I3);
      F4 = F4 + F5, R7 = DM(23, I5);
      F6 = F6 * F7;
      F4 = F4 + F6;
.GLOBAL wr_test122_else_71.;
wr_test122_else_71.:
      DM(49, I3) = R4;
      R5 = DM(9, I3);
      R0 = DM(10, I3);
      R0 = PASS R0;
      IF NE JUMP 0xbe7b6a;                   // -> wr_test122_else_72.
      R0 = DM(11, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbe7b5a;                   // -> wr_test122_else_73.
      R0 = R0 - 1;
      DM(11, I3) = R0;
      JUMP 0xbe7b67;                         // -> wr_test122_fi_74.
.GLOBAL wr_test122_else_73.;
wr_test122_else_73.:
      R6 = DM(0x2e551c);
      F5 = F5 + F6;
      COMP(F5, F15);
      IF LT JUMP 0xbe7b67;                   // -> wr_test122_else_75.
      R5 = 0x3f800000;                  // 1.0
      DM(10, I3) = R5;
.GLOBAL wr_test122_else_75.;
wr_test122_else_75.:
.GLOBAL wr_test122_fi_74.;
wr_test122_fi_74.:
      JUMP 0xbe7b76;                         // -> wr_test122_fi_76.
.GLOBAL wr_test122_else_72.;
wr_test122_else_72.:
      R6 = DM(0x2e552c);
      F6 = F6 - F5, R7 = DM(-18, I5);
      F6 = F6 * F7;
      F5 = F5 + F6, R6 = DM(-16, I5);
      F5 = MAX(F5, F6);
.GLOBAL wr_test122_fi_76.;
wr_test122_fi_76.:
      DM(9, I3) = R5;
      R7 = DM(25, I3);
      F6 = F15 - F5;
      F6 = F6 * F7;
      F5 = F5 + F6;
      F5 = F5 * F14;
      F4 = F4 * F5;
      DM(7, I3) = R4;
      R6 = DM(0x2e54b4);
      F4 = F4 * F6;
      F10 = F10 + F4, R2 = DM(0, I3);
      R6 = DM(0x2e54f0);
      F6 = F2 + F6;
      COMP(F6, F15);
      IF LT JUMP 0xbe7b93;                   // -> wr_test122_else_77.
      F6 = F6 - F15;
.GLOBAL wr_test122_else_77.;
wr_test122_else_77.:
      DM(0, I3) = R6;
      R14 = DM(0x2e5508);
      R14 = PASS R14;
      IF NE JUMP 0xbe7ba5;                   // -> wr_test122_else_78.
      R5 = DM(1, I3);
      DM(2, I3) = R5;
      R4 = 0x0;                         // 0.0
      JUMP 0xbe7bf7;                         // -> wr_test122_fi_79.
.GLOBAL wr_test122_else_78.;
wr_test122_else_78.:
      R4 = 0x0;                         // 0.0
      R5 = DM(7, I3);
      R6 = DM(0x2e54c0);
      F5 = F5 * F6;
      F4 = F4 + F5, R5 = DM(13, I3);
      R6 = DM(0x2e54c4);
      F5 = F5 * F6;
      F4 = F4 + F5, R5 = DM(19, I3);
      R6 = DM(0x2e54c8);
      F5 = F5 * F6;
      F4 = F4 + F5;
      F4 = F4 * F11, R5 = DM(1, I3);
      R6 = DM(2, I3);
      DM(2, I3) = R5;
      F5 = F5 + F6, R6 = DM(-23, I5);
      F5 = F5 * F6;
      F4 = F4 + F5;
      F4 = F4 + F2;
      R0 = TRUNC F4;
      F1 = FLOAT R0 BY R8;
      COMP(F4, F1);
      IF GE JUMP 0xbe7bd2;                   // -> wr_test122_else_80.
      F1 = F1 - F15;
.GLOBAL wr_test122_else_80.;
wr_test122_else_80.:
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
.GLOBAL wr_test122_fi_79.;
wr_test122_fi_79.:
      R5 = DM(44, I3);
      DM(44, I3) = R4;
      R7 = DM(0x2e55b0);
      COMP(R7, R15);
      IF EQ JUMP 0xbe7c0d;                   // -> wr_test122_else_81.
      F4 = F4 * F7, R7 = DM(19, I5);
      F5 = F5 * F7;
      R6 = DM(48, I3);
      F4 = F4 + F5, R7 = DM(20, I5);
      F6 = F6 * F7;
      F4 = F4 + F6;
.GLOBAL wr_test122_else_81.;
wr_test122_else_81.:
      DM(48, I3) = R4;
      R5 = DM(3, I3);
      R0 = DM(4, I3);
      R0 = PASS R0;
      IF NE JUMP 0xbe7c33;                   // -> wr_test122_else_82.
      R0 = DM(5, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbe7c23;                   // -> wr_test122_else_83.
      R0 = R0 - 1;
      DM(5, I3) = R0;
      JUMP 0xbe7c30;                         // -> wr_test122_fi_84.
.GLOBAL wr_test122_else_83.;
wr_test122_else_83.:
      R6 = DM(0x2e54f4);
      F5 = F5 + F6;
      COMP(F5, F15);
      IF LT JUMP 0xbe7c30;                   // -> wr_test122_else_85.
      R5 = 0x3f800000;                  // 1.0
      DM(4, I3) = R5;
.GLOBAL wr_test122_else_85.;
wr_test122_else_85.:
.GLOBAL wr_test122_fi_84.;
wr_test122_fi_84.:
      JUMP 0xbe7c3f;                         // -> wr_test122_fi_86.
.GLOBAL wr_test122_else_82.;
wr_test122_else_82.:
      R6 = DM(0x2e5504);
      F6 = F6 - F5, R7 = DM(-28, I5);
      F6 = F6 * F7;
      F5 = F5 + F6, R6 = DM(-26, I5);
      F5 = MAX(F5, F6);
.GLOBAL wr_test122_fi_86.;
wr_test122_fi_86.:
      DM(3, I3) = R5;
      R7 = DM(24, I3);
      F6 = F15 - F5;
      F6 = F6 * F7;
      F5 = F5 + F6;
      F5 = F5 * F14;
      F4 = F4 * F5;
      DM(1, I3) = R4;
      R6 = DM(0x2e54b0);
      F4 = F4 * F6;
      F10 = F10 + F4;
      R12 = 0x3eff64c1;                 // 0.4988155663013458
      F10 = F10 * F12;
      R13 = PASS R13;
      IF NE JUMP 0xbe7c5a;                   // -> wr_test122_else_87.
      R10 = 0x0;                        // 0.0
.GLOBAL wr_test122_else_87.;
wr_test122_else_87.:
      DM(I4, M6) = F10;
      R9 = R9 - 1;
      IF NE JUMP 0xbe7954;                   // -> wr_test122_loop_46.
.GLOBAL wr_test122_fi_45.;
wr_test122_fi_45.:
      JUMP 0xbe82dd;                         // -> wr_test122_fi_88.
.GLOBAL wr_test122_else_1.;
wr_test122_else_1.:
      R14 = 0x0;
      R9 = 0x20;
.GLOBAL wr_test122_loop_89.;
wr_test122_loop_89.:
      R10 = 0x0;                        // 0.0
      R2 = DM(18, I3);
      R6 = DM(0x2e5568);
      F6 = F2 + F6;
      COMP(F6, F15);
      IF LT JUMP 0xbe7c74;                   // -> wr_test122_else_90.
      F6 = F6 - F15;
.GLOBAL wr_test122_else_90.;
wr_test122_else_90.:
      DM(18, I3) = R6;
      R8 = DM(0x2e559c);
      R12 = 0x8;
      COMP(R8, R12);
      IF LT JUMP 0xbe7ce7;                   // -> wr_test122_else_91.
      R5 = DM(19, I3);
      DM(20, I3) = R5;
      R4 = DM(28, I3);
      R5 = LSHIFT R4 BY 13;
      R12 = R4 AND R5;
      R4 = R4 OR R5;
      R4 = R4 - R12;
      R5 = LSHIFT R4 BY -17;
      R12 = R4 AND R5;
      R4 = R4 OR R5;
      R4 = R4 - R12;
      R5 = LSHIFT R4 BY 5;
      R12 = R4 AND R5;
      R4 = R4 OR R5;
      R4 = R4 - R12;
      DM(28, I3) = R4;
      R12 = -0x1f;
      F4 = FLOAT R4 BY R12;
      R12 = 0x9;
      COMP(R8, R12);
      IF NE JUMP 0xbe7ce4;                   // -> wr_test122_else_92.
      R12 = 0x3e3d3c36;                 // 0.18479999899864197
      F7 = F4 * F12;
      R5 = DM(41, I3);
      R12 = 0x3f7f65fe;                 // 0.9976500272750854
      F5 = F5 * F12;
      R12 = 0x3dcad8a1;                 // 0.0990459993481636
      F6 = F4 * F12;
      F5 = F5 + F6;
      DM(41, I3) = R5;
      F7 = F7 + F5;
      R5 = DM(42, I3);
      R12 = 0x3f76872b;                 // 0.9629999995231628
      F5 = F5 * F12;
      R12 = 0x3e97d0ff;                 // 0.29651638865470886
      F6 = F4 * F12;
      F5 = F5 + F6;
      DM(42, I3) = R5;
      F7 = F7 + F5;
      R5 = DM(43, I3);
      R12 = 0x3f11eb85;                 // 0.5699999928474426
      F5 = F5 * F12;
      R12 = 0x3f86be8c;                 // 1.052690029144287
      F6 = F4 * F12;
      F5 = F5 + F6;
      DM(43, I3) = R5;
      F7 = F7 + F5;
      R12 = 0x3e6b851f;                 // 0.23000000417232513
      F4 = F7 * F12;
      R12 = -0x40800000;                // -1.0
      F4 = MAX(F4, F12);
      F4 = MIN(F4, F15);
.GLOBAL wr_test122_else_92.;
wr_test122_else_92.:
      JUMP 0xbe7d87;                         // -> wr_test122_fi_93.
.GLOBAL wr_test122_else_91.;
wr_test122_else_91.:
      R4 = 0x0;                         // 0.0
      F4 = F4 * F11, R5 = DM(19, I3);
      R6 = DM(20, I3);
      DM(20, I3) = R5;
      F5 = F5 + F6, R6 = DM(7, I5);
      F5 = F5 * F6;
      F4 = F4 + F5;
      F4 = F4 + F2;
      R0 = TRUNC F4;
      F1 = FLOAT R0 BY R14;
      COMP(F4, F1);
      IF GE JUMP 0xbe7cff;                   // -> wr_test122_else_94.
      F1 = F1 - F15;
.GLOBAL wr_test122_else_94.;
wr_test122_else_94.:
      F4 = F4 - F1;
      R12 = 0x3;
      COMP(R8, R12);
      IF LT JUMP 0xbe7d34;                   // -> wr_test122_low_95.
      IF EQ JUMP 0xbe7d21;                   // -> wr_test122_half_98.
      R12 = 0x6;
      COMP(R8, R12);
      IF LT JUMP 0xbe7d50;                   // -> wr_test122_sin_96.
      R12 = 0x6;
      COMP(R8, R12);
      IF NE JUMP 0xbe7d1b;                   // -> wr_test122_else_100.
      R6 = 0x3e800000;                  // 0.25
      JUMP 0xbe7d1e;                         // -> wr_test122_fi_101.
.GLOBAL wr_test122_else_100.;
wr_test122_else_100.:
      R6 = 0x3e000000;                  // 0.125
.GLOBAL wr_test122_fi_101.;
wr_test122_fi_101.:
      JUMP 0xbe7d24;                         // -> wr_test122_pulse_99.
.GLOBAL wr_test122_half_98.;
wr_test122_half_98.:
      R6 = 0x3f000000;                  // 0.5
.GLOBAL wr_test122_pulse_99.;
wr_test122_pulse_99.:
      COMP(F4, F6);
      IF GE JUMP 0xbe7d2e;                   // -> wr_test122_else_102.
      R4 = 0x3f800000;                  // 1.0
      JUMP 0xbe7d31;                         // -> wr_test122_fi_103.
.GLOBAL wr_test122_else_102.;
wr_test122_else_102.:
      R4 = -0x40800000;                 // -1.0
.GLOBAL wr_test122_fi_103.;
wr_test122_fi_103.:
      JUMP 0xbe7d87;                         // -> wr_test122_shape_97.
.GLOBAL wr_test122_low_95.;
wr_test122_low_95.:
      R8 = PASS R8;
      IF EQ JUMP 0xbe7d50;                   // -> wr_test122_sin_96.
      R12 = 0x40000000;                 // 2.0
      F4 = F4 * F12;
      F4 = F4 - F15;
      R12 = 0x1;
      COMP(R8, R12);
      IF NE JUMP 0xbe7d4d;                   // -> wr_test122_else_104.
      F5 = F14 - F4;
      F4 = MAX(F4, F5);
      R12 = 0x40000000;                 // 2.0
      F4 = F4 * F12;
      F4 = F15 - F4;
.GLOBAL wr_test122_else_104.;
wr_test122_else_104.:
      JUMP 0xbe7d87;                         // -> wr_test122_shape_97.
.GLOBAL wr_test122_sin_96.;
wr_test122_sin_96.:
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
      IF EQ JUMP 0xbe7d87;                   // -> wr_test122_else_105.
      R12 = 0x4;
      COMP(R8, R12);
      IF NE JUMP 0xbe7d83;                   // -> wr_test122_else_106.
      F4 = MAX(F4, F14);
      JUMP 0xbe7d87;                         // -> wr_test122_fi_107.
.GLOBAL wr_test122_else_106.;
wr_test122_else_106.:
      F5 = F14 - F4;
      F4 = MAX(F4, F5);
.GLOBAL wr_test122_fi_107.;
wr_test122_fi_107.:
.GLOBAL wr_test122_else_105.;
wr_test122_else_105.:
.GLOBAL wr_test122_shape_97.;
wr_test122_shape_97.:
.GLOBAL wr_test122_fi_93.;
wr_test122_fi_93.:
      R5 = DM(47, I3);
      DM(47, I3) = R4;
      R7 = DM(0x2e55d4);
      COMP(R7, R15);
      IF EQ JUMP 0xbe7d9d;                   // -> wr_test122_else_108.
      F4 = F4 * F7, R7 = DM(28, I5);
      F5 = F5 * F7;
      R6 = DM(51, I3);
      F4 = F4 + F5, R7 = DM(29, I5);
      F6 = F6 * F7;
      F4 = F4 + F6;
.GLOBAL wr_test122_else_108.;
wr_test122_else_108.:
      DM(51, I3) = R4;
      R5 = DM(21, I3);
      R0 = DM(22, I3);
      R0 = PASS R0;
      IF NE JUMP 0xbe7dc3;                   // -> wr_test122_else_109.
      R0 = DM(23, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbe7db3;                   // -> wr_test122_else_110.
      R0 = R0 - 1;
      DM(23, I3) = R0;
      JUMP 0xbe7dc0;                         // -> wr_test122_fi_111.
.GLOBAL wr_test122_else_110.;
wr_test122_else_110.:
      R6 = DM(0x2e556c);
      F5 = F5 + F6;
      COMP(F5, F15);
      IF LT JUMP 0xbe7dc0;                   // -> wr_test122_else_112.
      R5 = 0x3f800000;                  // 1.0
      DM(22, I3) = R5;
.GLOBAL wr_test122_else_112.;
wr_test122_else_112.:
.GLOBAL wr_test122_fi_111.;
wr_test122_fi_111.:
      JUMP 0xbe7dcf;                         // -> wr_test122_fi_113.
.GLOBAL wr_test122_else_109.;
wr_test122_else_109.:
      R6 = DM(0x2e557c);
      F6 = F6 - F5, R7 = DM(2, I5);
      F6 = F6 * F7;
      F5 = F5 + F6, R6 = DM(4, I5);
      F5 = MAX(F5, F6);
.GLOBAL wr_test122_fi_113.;
wr_test122_fi_113.:
      DM(21, I3) = R5;
      R7 = DM(27, I3);
      R6 = DM(0x2e5588);
      COMP(R6, R7);
      IF EQ JUMP 0xbe7de8;                   // -> wr_test122_else_114.
      F6 = F6 - F7;
      R12 = 0x3c2aaaab;                 // 0.010416666977107525
      F6 = MIN(F6, F12);
      R12 = -0x43d55555;                // -0.010416666977107525
      F6 = MAX(F6, F12);
      F7 = F7 + F6;
      DM(27, I3) = R7;
.GLOBAL wr_test122_else_114.;
wr_test122_else_114.:
      F6 = F15 - F5;
      F6 = F6 * F7;
      F5 = F5 + F6, R12 = DM(6, I5);
      F5 = F5 * F12;
      F4 = F4 * F5;
      DM(19, I3) = R4;
      R6 = DM(0x2e54bc);
      F4 = F4 * F6;
      F10 = F10 + F4, R2 = DM(12, I3);
      R6 = DM(0x2e5540);
      F6 = F2 + F6;
      COMP(F6, F15);
      IF LT JUMP 0xbe7e03;                   // -> wr_test122_else_115.
      F6 = F6 - F15;
.GLOBAL wr_test122_else_115.;
wr_test122_else_115.:
      DM(12, I3) = R6;
      R8 = DM(0x2e5598);
      R12 = 0x8;
      COMP(R8, R12);
      IF LT JUMP 0xbe7e76;                   // -> wr_test122_else_116.
      R5 = DM(13, I3);
      DM(14, I3) = R5;
      R4 = DM(28, I3);
      R5 = LSHIFT R4 BY 13;
      R12 = R4 AND R5;
      R4 = R4 OR R5;
      R4 = R4 - R12;
      R5 = LSHIFT R4 BY -17;
      R12 = R4 AND R5;
      R4 = R4 OR R5;
      R4 = R4 - R12;
      R5 = LSHIFT R4 BY 5;
      R12 = R4 AND R5;
      R4 = R4 OR R5;
      R4 = R4 - R12;
      DM(28, I3) = R4;
      R12 = -0x1f;
      F4 = FLOAT R4 BY R12;
      R12 = 0x9;
      COMP(R8, R12);
      IF NE JUMP 0xbe7e73;                   // -> wr_test122_else_117.
      R12 = 0x3e3d3c36;                 // 0.18479999899864197
      F7 = F4 * F12;
      R5 = DM(38, I3);
      R12 = 0x3f7f65fe;                 // 0.9976500272750854
      F5 = F5 * F12;
      R12 = 0x3dcad8a1;                 // 0.0990459993481636
      F6 = F4 * F12;
      F5 = F5 + F6;
      DM(38, I3) = R5;
      F7 = F7 + F5;
      R5 = DM(39, I3);
      R12 = 0x3f76872b;                 // 0.9629999995231628
      F5 = F5 * F12;
      R12 = 0x3e97d0ff;                 // 0.29651638865470886
      F6 = F4 * F12;
      F5 = F5 + F6;
      DM(39, I3) = R5;
      F7 = F7 + F5;
      R5 = DM(40, I3);
      R12 = 0x3f11eb85;                 // 0.5699999928474426
      F5 = F5 * F12;
      R12 = 0x3f86be8c;                 // 1.052690029144287
      F6 = F4 * F12;
      F5 = F5 + F6;
      DM(40, I3) = R5;
      F7 = F7 + F5;
      R12 = 0x3e6b851f;                 // 0.23000000417232513
      F4 = F7 * F12;
      R12 = -0x40800000;                // -1.0
      F4 = MAX(F4, F12);
      F4 = MIN(F4, F15);
.GLOBAL wr_test122_else_117.;
wr_test122_else_117.:
      JUMP 0xbe7f1d;                         // -> wr_test122_fi_118.
.GLOBAL wr_test122_else_116.;
wr_test122_else_116.:
      R4 = 0x0;                         // 0.0
      R5 = DM(19, I3);
      R6 = DM(0x2e54e0);
      F5 = F5 * F6;
      F4 = F4 + F5;
      F4 = F4 * F11, R5 = DM(13, I3);
      R6 = DM(14, I3);
      DM(14, I3) = R5;
      F5 = F5 + F6, R6 = DM(-3, I5);
      F5 = F5 * F6;
      F4 = F4 + F5;
      F4 = F4 + F2;
      R0 = TRUNC F4;
      F1 = FLOAT R0 BY R14;
      COMP(F4, F1);
      IF GE JUMP 0xbe7e95;                   // -> wr_test122_else_119.
      F1 = F1 - F15;
.GLOBAL wr_test122_else_119.;
wr_test122_else_119.:
      F4 = F4 - F1;
      R12 = 0x3;
      COMP(R8, R12);
      IF LT JUMP 0xbe7eca;                   // -> wr_test122_low_120.
      IF EQ JUMP 0xbe7eb7;                   // -> wr_test122_half_123.
      R12 = 0x6;
      COMP(R8, R12);
      IF LT JUMP 0xbe7ee6;                   // -> wr_test122_sin_121.
      R12 = 0x6;
      COMP(R8, R12);
      IF NE JUMP 0xbe7eb1;                   // -> wr_test122_else_125.
      R6 = 0x3e800000;                  // 0.25
      JUMP 0xbe7eb4;                         // -> wr_test122_fi_126.
.GLOBAL wr_test122_else_125.;
wr_test122_else_125.:
      R6 = 0x3e000000;                  // 0.125
.GLOBAL wr_test122_fi_126.;
wr_test122_fi_126.:
      JUMP 0xbe7eba;                         // -> wr_test122_pulse_124.
.GLOBAL wr_test122_half_123.;
wr_test122_half_123.:
      R6 = 0x3f000000;                  // 0.5
.GLOBAL wr_test122_pulse_124.;
wr_test122_pulse_124.:
      COMP(F4, F6);
      IF GE JUMP 0xbe7ec4;                   // -> wr_test122_else_127.
      R4 = 0x3f800000;                  // 1.0
      JUMP 0xbe7ec7;                         // -> wr_test122_fi_128.
.GLOBAL wr_test122_else_127.;
wr_test122_else_127.:
      R4 = -0x40800000;                 // -1.0
.GLOBAL wr_test122_fi_128.;
wr_test122_fi_128.:
      JUMP 0xbe7f1d;                         // -> wr_test122_shape_122.
.GLOBAL wr_test122_low_120.;
wr_test122_low_120.:
      R8 = PASS R8;
      IF EQ JUMP 0xbe7ee6;                   // -> wr_test122_sin_121.
      R12 = 0x40000000;                 // 2.0
      F4 = F4 * F12;
      F4 = F4 - F15;
      R12 = 0x1;
      COMP(R8, R12);
      IF NE JUMP 0xbe7ee3;                   // -> wr_test122_else_129.
      F5 = F14 - F4;
      F4 = MAX(F4, F5);
      R12 = 0x40000000;                 // 2.0
      F4 = F4 * F12;
      F4 = F15 - F4;
.GLOBAL wr_test122_else_129.;
wr_test122_else_129.:
      JUMP 0xbe7f1d;                         // -> wr_test122_shape_122.
.GLOBAL wr_test122_sin_121.;
wr_test122_sin_121.:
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
      IF EQ JUMP 0xbe7f1d;                   // -> wr_test122_else_130.
      R12 = 0x4;
      COMP(R8, R12);
      IF NE JUMP 0xbe7f19;                   // -> wr_test122_else_131.
      F4 = MAX(F4, F14);
      JUMP 0xbe7f1d;                         // -> wr_test122_fi_132.
.GLOBAL wr_test122_else_131.;
wr_test122_else_131.:
      F5 = F14 - F4;
      F4 = MAX(F4, F5);
.GLOBAL wr_test122_fi_132.;
wr_test122_fi_132.:
.GLOBAL wr_test122_else_130.;
wr_test122_else_130.:
.GLOBAL wr_test122_shape_122.;
wr_test122_shape_122.:
.GLOBAL wr_test122_fi_118.;
wr_test122_fi_118.:
      R5 = DM(46, I3);
      DM(46, I3) = R4;
      R7 = DM(0x2e55c8);
      COMP(R7, R15);
      IF EQ JUMP 0xbe7f33;                   // -> wr_test122_else_133.
      F4 = F4 * F7, R7 = DM(25, I5);
      F5 = F5 * F7;
      R6 = DM(50, I3);
      F4 = F4 + F5, R7 = DM(26, I5);
      F6 = F6 * F7;
      F4 = F4 + F6;
.GLOBAL wr_test122_else_133.;
wr_test122_else_133.:
      DM(50, I3) = R4;
      R5 = DM(15, I3);
      R0 = DM(16, I3);
      R0 = PASS R0;
      IF NE JUMP 0xbe7f59;                   // -> wr_test122_else_134.
      R0 = DM(17, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbe7f49;                   // -> wr_test122_else_135.
      R0 = R0 - 1;
      DM(17, I3) = R0;
      JUMP 0xbe7f56;                         // -> wr_test122_fi_136.
.GLOBAL wr_test122_else_135.;
wr_test122_else_135.:
      R6 = DM(0x2e5544);
      F5 = F5 + F6;
      COMP(F5, F15);
      IF LT JUMP 0xbe7f56;                   // -> wr_test122_else_137.
      R5 = 0x3f800000;                  // 1.0
      DM(16, I3) = R5;
.GLOBAL wr_test122_else_137.;
wr_test122_else_137.:
.GLOBAL wr_test122_fi_136.;
wr_test122_fi_136.:
      JUMP 0xbe7f65;                         // -> wr_test122_fi_138.
.GLOBAL wr_test122_else_134.;
wr_test122_else_134.:
      R6 = DM(0x2e5554);
      F6 = F6 - F5, R7 = DM(-8, I5);
      F6 = F6 * F7;
      F5 = F5 + F6, R6 = DM(-6, I5);
      F5 = MAX(F5, F6);
.GLOBAL wr_test122_fi_138.;
wr_test122_fi_138.:
      DM(15, I3) = R5;
      R7 = DM(26, I3);
      R6 = DM(0x2e5560);
      COMP(R6, R7);
      IF EQ JUMP 0xbe7f7e;                   // -> wr_test122_else_139.
      F6 = F6 - F7;
      R12 = 0x3c2aaaab;                 // 0.010416666977107525
      F6 = MIN(F6, F12);
      R12 = -0x43d55555;                // -0.010416666977107525
      F6 = MAX(F6, F12);
      F7 = F7 + F6;
      DM(26, I3) = R7;
.GLOBAL wr_test122_else_139.;
wr_test122_else_139.:
      F6 = F15 - F5;
      F6 = F6 * F7;
      F5 = F5 + F6, R12 = DM(-4, I5);
      F5 = F5 * F12;
      F4 = F4 * F5;
      DM(13, I3) = R4;
      R6 = DM(0x2e54b8);
      F4 = F4 * F6;
      F10 = F10 + F4, R2 = DM(6, I3);
      R6 = DM(0x2e5518);
      F6 = F2 + F6;
      COMP(F6, F15);
      IF LT JUMP 0xbe7f99;                   // -> wr_test122_else_140.
      F6 = F6 - F15;
.GLOBAL wr_test122_else_140.;
wr_test122_else_140.:
      DM(6, I3) = R6;
      R8 = DM(0x2e5594);
      R12 = 0x8;
      COMP(R8, R12);
      IF LT JUMP 0xbe800c;                   // -> wr_test122_else_141.
      R5 = DM(7, I3);
      DM(8, I3) = R5;
      R4 = DM(28, I3);
      R5 = LSHIFT R4 BY 13;
      R12 = R4 AND R5;
      R4 = R4 OR R5;
      R4 = R4 - R12;
      R5 = LSHIFT R4 BY -17;
      R12 = R4 AND R5;
      R4 = R4 OR R5;
      R4 = R4 - R12;
      R5 = LSHIFT R4 BY 5;
      R12 = R4 AND R5;
      R4 = R4 OR R5;
      R4 = R4 - R12;
      DM(28, I3) = R4;
      R12 = -0x1f;
      F4 = FLOAT R4 BY R12;
      R12 = 0x9;
      COMP(R8, R12);
      IF NE JUMP 0xbe8009;                   // -> wr_test122_else_142.
      R12 = 0x3e3d3c36;                 // 0.18479999899864197
      F7 = F4 * F12;
      R5 = DM(35, I3);
      R12 = 0x3f7f65fe;                 // 0.9976500272750854
      F5 = F5 * F12;
      R12 = 0x3dcad8a1;                 // 0.0990459993481636
      F6 = F4 * F12;
      F5 = F5 + F6;
      DM(35, I3) = R5;
      F7 = F7 + F5;
      R5 = DM(36, I3);
      R12 = 0x3f76872b;                 // 0.9629999995231628
      F5 = F5 * F12;
      R12 = 0x3e97d0ff;                 // 0.29651638865470886
      F6 = F4 * F12;
      F5 = F5 + F6;
      DM(36, I3) = R5;
      F7 = F7 + F5;
      R5 = DM(37, I3);
      R12 = 0x3f11eb85;                 // 0.5699999928474426
      F5 = F5 * F12;
      R12 = 0x3f86be8c;                 // 1.052690029144287
      F6 = F4 * F12;
      F5 = F5 + F6;
      DM(37, I3) = R5;
      F7 = F7 + F5;
      R12 = 0x3e6b851f;                 // 0.23000000417232513
      F4 = F7 * F12;
      R12 = -0x40800000;                // -1.0
      F4 = MAX(F4, F12);
      F4 = MIN(F4, F15);
.GLOBAL wr_test122_else_142.;
wr_test122_else_142.:
      JUMP 0xbe80ba;                         // -> wr_test122_fi_143.
.GLOBAL wr_test122_else_141.;
wr_test122_else_141.:
      R4 = 0x0;                         // 0.0
      R5 = DM(13, I3);
      R6 = DM(0x2e54d0);
      F5 = F5 * F6;
      F4 = F4 + F5, R5 = DM(19, I3);
      R6 = DM(0x2e54d4);
      F5 = F5 * F6;
      F4 = F4 + F5;
      F4 = F4 * F11, R5 = DM(7, I3);
      R6 = DM(8, I3);
      DM(8, I3) = R5;
      F5 = F5 + F6, R6 = DM(-13, I5);
      F5 = F5 * F6;
      F4 = F4 + F5;
      F4 = F4 + F2;
      R0 = TRUNC F4;
      F1 = FLOAT R0 BY R14;
      COMP(F4, F1);
      IF GE JUMP 0xbe8032;                   // -> wr_test122_else_144.
      F1 = F1 - F15;
.GLOBAL wr_test122_else_144.;
wr_test122_else_144.:
      F4 = F4 - F1;
      R12 = 0x3;
      COMP(R8, R12);
      IF LT JUMP 0xbe8067;                   // -> wr_test122_low_145.
      IF EQ JUMP 0xbe8054;                   // -> wr_test122_half_148.
      R12 = 0x6;
      COMP(R8, R12);
      IF LT JUMP 0xbe8083;                   // -> wr_test122_sin_146.
      R12 = 0x6;
      COMP(R8, R12);
      IF NE JUMP 0xbe804e;                   // -> wr_test122_else_150.
      R6 = 0x3e800000;                  // 0.25
      JUMP 0xbe8051;                         // -> wr_test122_fi_151.
.GLOBAL wr_test122_else_150.;
wr_test122_else_150.:
      R6 = 0x3e000000;                  // 0.125
.GLOBAL wr_test122_fi_151.;
wr_test122_fi_151.:
      JUMP 0xbe8057;                         // -> wr_test122_pulse_149.
.GLOBAL wr_test122_half_148.;
wr_test122_half_148.:
      R6 = 0x3f000000;                  // 0.5
.GLOBAL wr_test122_pulse_149.;
wr_test122_pulse_149.:
      COMP(F4, F6);
      IF GE JUMP 0xbe8061;                   // -> wr_test122_else_152.
      R4 = 0x3f800000;                  // 1.0
      JUMP 0xbe8064;                         // -> wr_test122_fi_153.
.GLOBAL wr_test122_else_152.;
wr_test122_else_152.:
      R4 = -0x40800000;                 // -1.0
.GLOBAL wr_test122_fi_153.;
wr_test122_fi_153.:
      JUMP 0xbe80ba;                         // -> wr_test122_shape_147.
.GLOBAL wr_test122_low_145.;
wr_test122_low_145.:
      R8 = PASS R8;
      IF EQ JUMP 0xbe8083;                   // -> wr_test122_sin_146.
      R12 = 0x40000000;                 // 2.0
      F4 = F4 * F12;
      F4 = F4 - F15;
      R12 = 0x1;
      COMP(R8, R12);
      IF NE JUMP 0xbe8080;                   // -> wr_test122_else_154.
      F5 = F14 - F4;
      F4 = MAX(F4, F5);
      R12 = 0x40000000;                 // 2.0
      F4 = F4 * F12;
      F4 = F15 - F4;
.GLOBAL wr_test122_else_154.;
wr_test122_else_154.:
      JUMP 0xbe80ba;                         // -> wr_test122_shape_147.
.GLOBAL wr_test122_sin_146.;
wr_test122_sin_146.:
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
      IF EQ JUMP 0xbe80ba;                   // -> wr_test122_else_155.
      R12 = 0x4;
      COMP(R8, R12);
      IF NE JUMP 0xbe80b6;                   // -> wr_test122_else_156.
      F4 = MAX(F4, F14);
      JUMP 0xbe80ba;                         // -> wr_test122_fi_157.
.GLOBAL wr_test122_else_156.;
wr_test122_else_156.:
      F5 = F14 - F4;
      F4 = MAX(F4, F5);
.GLOBAL wr_test122_fi_157.;
wr_test122_fi_157.:
.GLOBAL wr_test122_else_155.;
wr_test122_else_155.:
.GLOBAL wr_test122_shape_147.;
wr_test122_shape_147.:
.GLOBAL wr_test122_fi_143.;
wr_test122_fi_143.:
      R5 = DM(45, I3);
      DM(45, I3) = R4;
      R7 = DM(0x2e55bc);
      COMP(R7, R15);
      IF EQ JUMP 0xbe80d0;                   // -> wr_test122_else_158.
      F4 = F4 * F7, R7 = DM(22, I5);
      F5 = F5 * F7;
      R6 = DM(49, I3);
      F4 = F4 + F5, R7 = DM(23, I5);
      F6 = F6 * F7;
      F4 = F4 + F6;
.GLOBAL wr_test122_else_158.;
wr_test122_else_158.:
      DM(49, I3) = R4;
      R5 = DM(9, I3);
      R0 = DM(10, I3);
      R0 = PASS R0;
      IF NE JUMP 0xbe80f6;                   // -> wr_test122_else_159.
      R0 = DM(11, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbe80e6;                   // -> wr_test122_else_160.
      R0 = R0 - 1;
      DM(11, I3) = R0;
      JUMP 0xbe80f3;                         // -> wr_test122_fi_161.
.GLOBAL wr_test122_else_160.;
wr_test122_else_160.:
      R6 = DM(0x2e551c);
      F5 = F5 + F6;
      COMP(F5, F15);
      IF LT JUMP 0xbe80f3;                   // -> wr_test122_else_162.
      R5 = 0x3f800000;                  // 1.0
      DM(10, I3) = R5;
.GLOBAL wr_test122_else_162.;
wr_test122_else_162.:
.GLOBAL wr_test122_fi_161.;
wr_test122_fi_161.:
      JUMP 0xbe8102;                         // -> wr_test122_fi_163.
.GLOBAL wr_test122_else_159.;
wr_test122_else_159.:
      R6 = DM(0x2e552c);
      F6 = F6 - F5, R7 = DM(-18, I5);
      F6 = F6 * F7;
      F5 = F5 + F6, R6 = DM(-16, I5);
      F5 = MAX(F5, F6);
.GLOBAL wr_test122_fi_163.;
wr_test122_fi_163.:
      DM(9, I3) = R5;
      R7 = DM(25, I3);
      R6 = DM(0x2e5538);
      COMP(R6, R7);
      IF EQ JUMP 0xbe811b;                   // -> wr_test122_else_164.
      F6 = F6 - F7;
      R12 = 0x3c2aaaab;                 // 0.010416666977107525
      F6 = MIN(F6, F12);
      R12 = -0x43d55555;                // -0.010416666977107525
      F6 = MAX(F6, F12);
      F7 = F7 + F6;
      DM(25, I3) = R7;
.GLOBAL wr_test122_else_164.;
wr_test122_else_164.:
      F6 = F15 - F5;
      F6 = F6 * F7;
      F5 = F5 + F6, R12 = DM(-14, I5);
      F5 = F5 * F12;
      F4 = F4 * F5;
      DM(7, I3) = R4;
      R6 = DM(0x2e54b4);
      F4 = F4 * F6;
      F10 = F10 + F4, R2 = DM(0, I3);
      R6 = DM(0x2e54f0);
      F6 = F2 + F6;
      COMP(F6, F15);
      IF LT JUMP 0xbe8136;                   // -> wr_test122_else_165.
      F6 = F6 - F15;
.GLOBAL wr_test122_else_165.;
wr_test122_else_165.:
      DM(0, I3) = R6;
      R8 = DM(0x2e5590);
      R12 = 0x8;
      COMP(R8, R12);
      IF LT JUMP 0xbe81a9;                   // -> wr_test122_else_166.
      R5 = DM(1, I3);
      DM(2, I3) = R5;
      R4 = DM(28, I3);
      R5 = LSHIFT R4 BY 13;
      R12 = R4 AND R5;
      R4 = R4 OR R5;
      R4 = R4 - R12;
      R5 = LSHIFT R4 BY -17;
      R12 = R4 AND R5;
      R4 = R4 OR R5;
      R4 = R4 - R12;
      R5 = LSHIFT R4 BY 5;
      R12 = R4 AND R5;
      R4 = R4 OR R5;
      R4 = R4 - R12;
      DM(28, I3) = R4;
      R12 = -0x1f;
      F4 = FLOAT R4 BY R12;
      R12 = 0x9;
      COMP(R8, R12);
      IF NE JUMP 0xbe81a6;                   // -> wr_test122_else_167.
      R12 = 0x3e3d3c36;                 // 0.18479999899864197
      F7 = F4 * F12;
      R5 = DM(32, I3);
      R12 = 0x3f7f65fe;                 // 0.9976500272750854
      F5 = F5 * F12;
      R12 = 0x3dcad8a1;                 // 0.0990459993481636
      F6 = F4 * F12;
      F5 = F5 + F6;
      DM(32, I3) = R5;
      F7 = F7 + F5;
      R5 = DM(33, I3);
      R12 = 0x3f76872b;                 // 0.9629999995231628
      F5 = F5 * F12;
      R12 = 0x3e97d0ff;                 // 0.29651638865470886
      F6 = F4 * F12;
      F5 = F5 + F6;
      DM(33, I3) = R5;
      F7 = F7 + F5;
      R5 = DM(34, I3);
      R12 = 0x3f11eb85;                 // 0.5699999928474426
      F5 = F5 * F12;
      R12 = 0x3f86be8c;                 // 1.052690029144287
      F6 = F4 * F12;
      F5 = F5 + F6;
      DM(34, I3) = R5;
      F7 = F7 + F5;
      R12 = 0x3e6b851f;                 // 0.23000000417232513
      F4 = F7 * F12;
      R12 = -0x40800000;                // -1.0
      F4 = MAX(F4, F12);
      F4 = MIN(F4, F15);
.GLOBAL wr_test122_else_167.;
wr_test122_else_167.:
      JUMP 0xbe825e;                         // -> wr_test122_fi_168.
.GLOBAL wr_test122_else_166.;
wr_test122_else_166.:
      R4 = 0x0;                         // 0.0
      R5 = DM(7, I3);
      R6 = DM(0x2e54c0);
      F5 = F5 * F6;
      F4 = F4 + F5, R5 = DM(13, I3);
      R6 = DM(0x2e54c4);
      F5 = F5 * F6;
      F4 = F4 + F5, R5 = DM(19, I3);
      R6 = DM(0x2e54c8);
      F5 = F5 * F6;
      F4 = F4 + F5;
      F4 = F4 * F11, R5 = DM(1, I3);
      R6 = DM(2, I3);
      DM(2, I3) = R5;
      F5 = F5 + F6, R6 = DM(-23, I5);
      F5 = F5 * F6;
      F4 = F4 + F5;
      F4 = F4 + F2;
      R0 = TRUNC F4;
      F1 = FLOAT R0 BY R14;
      COMP(F4, F1);
      IF GE JUMP 0xbe81d6;                   // -> wr_test122_else_169.
      F1 = F1 - F15;
.GLOBAL wr_test122_else_169.;
wr_test122_else_169.:
      F4 = F4 - F1;
      R12 = 0x3;
      COMP(R8, R12);
      IF LT JUMP 0xbe820b;                   // -> wr_test122_low_170.
      IF EQ JUMP 0xbe81f8;                   // -> wr_test122_half_173.
      R12 = 0x6;
      COMP(R8, R12);
      IF LT JUMP 0xbe8227;                   // -> wr_test122_sin_171.
      R12 = 0x6;
      COMP(R8, R12);
      IF NE JUMP 0xbe81f2;                   // -> wr_test122_else_175.
      R6 = 0x3e800000;                  // 0.25
      JUMP 0xbe81f5;                         // -> wr_test122_fi_176.
.GLOBAL wr_test122_else_175.;
wr_test122_else_175.:
      R6 = 0x3e000000;                  // 0.125
.GLOBAL wr_test122_fi_176.;
wr_test122_fi_176.:
      JUMP 0xbe81fb;                         // -> wr_test122_pulse_174.
.GLOBAL wr_test122_half_173.;
wr_test122_half_173.:
      R6 = 0x3f000000;                  // 0.5
.GLOBAL wr_test122_pulse_174.;
wr_test122_pulse_174.:
      COMP(F4, F6);
      IF GE JUMP 0xbe8205;                   // -> wr_test122_else_177.
      R4 = 0x3f800000;                  // 1.0
      JUMP 0xbe8208;                         // -> wr_test122_fi_178.
.GLOBAL wr_test122_else_177.;
wr_test122_else_177.:
      R4 = -0x40800000;                 // -1.0
.GLOBAL wr_test122_fi_178.;
wr_test122_fi_178.:
      JUMP 0xbe825e;                         // -> wr_test122_shape_172.
.GLOBAL wr_test122_low_170.;
wr_test122_low_170.:
      R8 = PASS R8;
      IF EQ JUMP 0xbe8227;                   // -> wr_test122_sin_171.
      R12 = 0x40000000;                 // 2.0
      F4 = F4 * F12;
      F4 = F4 - F15;
      R12 = 0x1;
      COMP(R8, R12);
      IF NE JUMP 0xbe8224;                   // -> wr_test122_else_179.
      F5 = F14 - F4;
      F4 = MAX(F4, F5);
      R12 = 0x40000000;                 // 2.0
      F4 = F4 * F12;
      F4 = F15 - F4;
.GLOBAL wr_test122_else_179.;
wr_test122_else_179.:
      JUMP 0xbe825e;                         // -> wr_test122_shape_172.
.GLOBAL wr_test122_sin_171.;
wr_test122_sin_171.:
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
      IF EQ JUMP 0xbe825e;                   // -> wr_test122_else_180.
      R12 = 0x4;
      COMP(R8, R12);
      IF NE JUMP 0xbe825a;                   // -> wr_test122_else_181.
      F4 = MAX(F4, F14);
      JUMP 0xbe825e;                         // -> wr_test122_fi_182.
.GLOBAL wr_test122_else_181.;
wr_test122_else_181.:
      F5 = F14 - F4;
      F4 = MAX(F4, F5);
.GLOBAL wr_test122_fi_182.;
wr_test122_fi_182.:
.GLOBAL wr_test122_else_180.;
wr_test122_else_180.:
.GLOBAL wr_test122_shape_172.;
wr_test122_shape_172.:
.GLOBAL wr_test122_fi_168.;
wr_test122_fi_168.:
      R5 = DM(44, I3);
      DM(44, I3) = R4;
      R7 = DM(0x2e55b0);
      COMP(R7, R15);
      IF EQ JUMP 0xbe8274;                   // -> wr_test122_else_183.
      F4 = F4 * F7, R7 = DM(19, I5);
      F5 = F5 * F7;
      R6 = DM(48, I3);
      F4 = F4 + F5, R7 = DM(20, I5);
      F6 = F6 * F7;
      F4 = F4 + F6;
.GLOBAL wr_test122_else_183.;
wr_test122_else_183.:
      DM(48, I3) = R4;
      R5 = DM(3, I3);
      R0 = DM(4, I3);
      R0 = PASS R0;
      IF NE JUMP 0xbe829a;                   // -> wr_test122_else_184.
      R0 = DM(5, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbe828a;                   // -> wr_test122_else_185.
      R0 = R0 - 1;
      DM(5, I3) = R0;
      JUMP 0xbe8297;                         // -> wr_test122_fi_186.
.GLOBAL wr_test122_else_185.;
wr_test122_else_185.:
      R6 = DM(0x2e54f4);
      F5 = F5 + F6;
      COMP(F5, F15);
      IF LT JUMP 0xbe8297;                   // -> wr_test122_else_187.
      R5 = 0x3f800000;                  // 1.0
      DM(4, I3) = R5;
.GLOBAL wr_test122_else_187.;
wr_test122_else_187.:
.GLOBAL wr_test122_fi_186.;
wr_test122_fi_186.:
      JUMP 0xbe82a6;                         // -> wr_test122_fi_188.
.GLOBAL wr_test122_else_184.;
wr_test122_else_184.:
      R6 = DM(0x2e5504);
      F6 = F6 - F5, R7 = DM(-28, I5);
      F6 = F6 * F7;
      F5 = F5 + F6, R6 = DM(-26, I5);
      F5 = MAX(F5, F6);
.GLOBAL wr_test122_fi_188.;
wr_test122_fi_188.:
      DM(3, I3) = R5;
      R7 = DM(24, I3);
      R6 = DM(0x2e5510);
      COMP(R6, R7);
      IF EQ JUMP 0xbe82bf;                   // -> wr_test122_else_189.
      F6 = F6 - F7;
      R12 = 0x3c2aaaab;                 // 0.010416666977107525
      F6 = MIN(F6, F12);
      R12 = -0x43d55555;                // -0.010416666977107525
      F6 = MAX(F6, F12);
      F7 = F7 + F6;
      DM(24, I3) = R7;
.GLOBAL wr_test122_else_189.;
wr_test122_else_189.:
      F6 = F15 - F5;
      F6 = F6 * F7;
      F5 = F5 + F6, R12 = DM(-24, I5);
      F5 = F5 * F12;
      F4 = F4 * F5;
      DM(1, I3) = R4;
      R6 = DM(0x2e54b0);
      F4 = F4 * F6;
      F10 = F10 + F4;
      R12 = 0x3eff64c1;                 // 0.4988155663013458
      F10 = F10 * F12;
      R13 = PASS R13;
      IF NE JUMP 0xbe82d8;                   // -> wr_test122_else_190.
      R10 = 0x0;                        // 0.0
.GLOBAL wr_test122_else_190.;
wr_test122_else_190.:
      DM(I4, M6) = F10;
      R9 = R9 - 1;
      IF NE JUMP 0xbe7c66;                   // -> wr_test122_loop_89.
.GLOBAL wr_test122_fi_88.;
wr_test122_fi_88.:

      JUMP 0xbe849d;
      R12 = DM(0x2dde9c);
.wr_a..end:
      .type wr_a.,STT_FUNC;
