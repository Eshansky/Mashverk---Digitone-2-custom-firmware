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
      R9 = PASS R9;
      IF NE JUMP 0xbe7d59;                   // -> wr_test122_else_76.
      R0 = DM(0x2e5400);
      R0 = PASS R0;
      IF NE JUMP 0xbe79c8;                   // -> wr_test122_else_77.
      R9 = 0x20;
.GLOBAL wr_test122_loop_78.;
wr_test122_loop_78.:
      R14 = DM(0x2e5580);
      R14 = PASS R14;
      IF NE JUMP 0xbe76b7;                   // -> wr_test122_else_79.
      R5 = DM(19, I3);
      DM(20, I3) = R5;
      R5 = DM(18, I3);
      R6 = DM(0x2e5568);
      F6 = F5 + F6;
      R12 = 0x3f800000;                 // 1.0
      COMP(F6, F12);
      IF LT JUMP 0xbe76b0;                   // -> wr_test122_else_80.
      F6 = F6 - F12;
.GLOBAL wr_test122_else_80.;
wr_test122_else_80.:
      DM(18, I3) = R6;
      R4 = 0x0;                         // 0.0
      JUMP 0xbe770d;                         // -> wr_test122_fi_81.
.GLOBAL wr_test122_else_79.;
wr_test122_else_79.:
      R4 = 0x0;                         // 0.0
      R5 = DM(19, I3);
      R6 = DM(20, I3);
      DM(20, I3) = R5;
      F5 = F5 + F6, R6 = DM(7, I5);
      F5 = F5 * F6;
      F4 = F4 + F5, R5 = DM(18, I3);
      R6 = DM(0x2e5568);
      F6 = F5 + F6;
      R12 = 0x3f800000;                 // 1.0
      COMP(F6, F12);
      IF LT JUMP 0xbe76d3;                   // -> wr_test122_else_82.
      F6 = F6 - F12;
.GLOBAL wr_test122_else_82.;
wr_test122_else_82.:
      DM(18, I3) = R6;
      F4 = F4 + F5;
      R0 = TRUNC F4;
      R12 = 0x0;
      F1 = FLOAT R0 BY R12;
      COMP(F4, F1);
      IF GE JUMP 0xbe76e4;                   // -> wr_test122_else_83.
      R12 = 0x3f800000;                 // 1.0
      F1 = F1 - F12;
.GLOBAL wr_test122_else_83.;
wr_test122_else_83.:
      F4 = F4 - F1;
      R12 = 0x43800000;                 // 256.0
      F4 = F4 * F12;
      R12 = 0x0;
      F4 = MAX(F4, F12);
      R12 = 0x437fffbe;                 // 255.99899291992188
      F4 = MIN(F4, F12);
      R0 = TRUNC F4;
      R12 = 0x0;
      F1 = FLOAT R0 BY R12;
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
.GLOBAL wr_test122_fi_81.;
wr_test122_fi_81.:
      R5 = DM(47, I3);
      DM(47, I3) = R4;
      R6 = DM(51, I3);
      R7 = DM(0x2e55d4);
      F4 = F4 * F7, R7 = DM(28, I5);
      F5 = F5 * F7;
      F4 = F4 + F5, R7 = DM(29, I5);
      F6 = F6 * F7;
      F4 = F4 + F6;
      DM(51, I3) = R4;
      R5 = DM(21, I3);
      R0 = DM(22, I3);
      R0 = PASS R0;
      IF NE JUMP 0xbe774a;                   // -> wr_test122_else_84.
      R0 = DM(23, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbe7737;                   // -> wr_test122_else_85.
      R12 = 0x1;
      R0 = R0 - R12;
      DM(23, I3) = R0;
      JUMP 0xbe7747;                         // -> wr_test122_fi_86.
.GLOBAL wr_test122_else_85.;
wr_test122_else_85.:
      R6 = DM(0x2e556c);
      F5 = F5 + F6;
      R12 = 0x3f800000;                 // 1.0
      COMP(F5, F12);
      IF LT JUMP 0xbe7747;                   // -> wr_test122_else_87.
      R5 = 0x3f800000;                  // 1.0
      DM(22, I3) = R5;
.GLOBAL wr_test122_else_87.;
wr_test122_else_87.:
.GLOBAL wr_test122_fi_86.;
wr_test122_fi_86.:
      JUMP 0xbe7756;                         // -> wr_test122_fi_88.
.GLOBAL wr_test122_else_84.;
wr_test122_else_84.:
      R6 = DM(0x2e557c);
      F6 = F6 - F5, R7 = DM(2, I5);
      F6 = F6 * F7;
      F5 = F5 + F6, R6 = DM(4, I5);
      F5 = MAX(F5, F6);
.GLOBAL wr_test122_fi_88.;
wr_test122_fi_88.:
      DM(21, I3) = R5;
      F5 = F5 * F14;
      F4 = F4 * F5;
      DM(19, I3) = R4;
      R14 = DM(0x2e5558);
      R14 = PASS R14;
      IF NE JUMP 0xbe777d;                   // -> wr_test122_else_89.
      R5 = DM(13, I3);
      DM(14, I3) = R5;
      R5 = DM(12, I3);
      R6 = DM(0x2e5540);
      F6 = F5 + F6;
      R12 = 0x3f800000;                 // 1.0
      COMP(F6, F12);
      IF LT JUMP 0xbe7776;                   // -> wr_test122_else_90.
      F6 = F6 - F12;
.GLOBAL wr_test122_else_90.;
wr_test122_else_90.:
      DM(12, I3) = R6;
      R4 = 0x0;                         // 0.0
      JUMP 0xbe77d2;                         // -> wr_test122_fi_91.
.GLOBAL wr_test122_else_89.;
wr_test122_else_89.:
      F4 = F4 * F11, R5 = DM(13, I3);
      R6 = DM(14, I3);
      DM(14, I3) = R5;
      F5 = F5 + F6, R6 = DM(-3, I5);
      F5 = F5 * F6;
      F4 = F4 + F5, R5 = DM(12, I3);
      R6 = DM(0x2e5540);
      F6 = F5 + F6;
      R12 = 0x3f800000;                 // 1.0
      COMP(F6, F12);
      IF LT JUMP 0xbe7798;                   // -> wr_test122_else_92.
      F6 = F6 - F12;
.GLOBAL wr_test122_else_92.;
wr_test122_else_92.:
      DM(12, I3) = R6;
      F4 = F4 + F5;
      R0 = TRUNC F4;
      R12 = 0x0;
      F1 = FLOAT R0 BY R12;
      COMP(F4, F1);
      IF GE JUMP 0xbe77a9;                   // -> wr_test122_else_93.
      R12 = 0x3f800000;                 // 1.0
      F1 = F1 - F12;
.GLOBAL wr_test122_else_93.;
wr_test122_else_93.:
      F4 = F4 - F1;
      R12 = 0x43800000;                 // 256.0
      F4 = F4 * F12;
      R12 = 0x0;
      F4 = MAX(F4, F12);
      R12 = 0x437fffbe;                 // 255.99899291992188
      F4 = MIN(F4, F12);
      R0 = TRUNC F4;
      R12 = 0x0;
      F1 = FLOAT R0 BY R12;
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
.GLOBAL wr_test122_fi_91.;
wr_test122_fi_91.:
      R5 = DM(46, I3);
      DM(46, I3) = R4;
      R6 = DM(50, I3);
      R7 = DM(0x2e55c8);
      F4 = F4 * F7, R7 = DM(25, I5);
      F5 = F5 * F7;
      F4 = F4 + F5, R7 = DM(26, I5);
      F6 = F6 * F7;
      F4 = F4 + F6;
      DM(50, I3) = R4;
      R5 = DM(15, I3);
      R0 = DM(16, I3);
      R0 = PASS R0;
      IF NE JUMP 0xbe780f;                   // -> wr_test122_else_94.
      R0 = DM(17, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbe77fc;                   // -> wr_test122_else_95.
      R12 = 0x1;
      R0 = R0 - R12;
      DM(17, I3) = R0;
      JUMP 0xbe780c;                         // -> wr_test122_fi_96.
.GLOBAL wr_test122_else_95.;
wr_test122_else_95.:
      R6 = DM(0x2e5544);
      F5 = F5 + F6;
      R12 = 0x3f800000;                 // 1.0
      COMP(F5, F12);
      IF LT JUMP 0xbe780c;                   // -> wr_test122_else_97.
      R5 = 0x3f800000;                  // 1.0
      DM(16, I3) = R5;
.GLOBAL wr_test122_else_97.;
wr_test122_else_97.:
.GLOBAL wr_test122_fi_96.;
wr_test122_fi_96.:
      JUMP 0xbe781b;                         // -> wr_test122_fi_98.
.GLOBAL wr_test122_else_94.;
wr_test122_else_94.:
      R6 = DM(0x2e5554);
      F6 = F6 - F5, R7 = DM(-8, I5);
      F6 = F6 * F7;
      F5 = F5 + F6, R6 = DM(-6, I5);
      F5 = MAX(F5, F6);
.GLOBAL wr_test122_fi_98.;
wr_test122_fi_98.:
      DM(15, I3) = R5;
      F5 = F5 * F14;
      F4 = F4 * F5;
      DM(13, I3) = R4;
      R14 = DM(0x2e5530);
      R14 = PASS R14;
      IF NE JUMP 0xbe7842;                   // -> wr_test122_else_99.
      R5 = DM(7, I3);
      DM(8, I3) = R5;
      R5 = DM(6, I3);
      R6 = DM(0x2e5518);
      F6 = F5 + F6;
      R12 = 0x3f800000;                 // 1.0
      COMP(F6, F12);
      IF LT JUMP 0xbe783b;                   // -> wr_test122_else_100.
      F6 = F6 - F12;
.GLOBAL wr_test122_else_100.;
wr_test122_else_100.:
      DM(6, I3) = R6;
      R4 = 0x0;                         // 0.0
      JUMP 0xbe7897;                         // -> wr_test122_fi_101.
.GLOBAL wr_test122_else_99.;
wr_test122_else_99.:
      F4 = F4 * F11, R5 = DM(7, I3);
      R6 = DM(8, I3);
      DM(8, I3) = R5;
      F5 = F5 + F6, R6 = DM(-13, I5);
      F5 = F5 * F6;
      F4 = F4 + F5, R5 = DM(6, I3);
      R6 = DM(0x2e5518);
      F6 = F5 + F6;
      R12 = 0x3f800000;                 // 1.0
      COMP(F6, F12);
      IF LT JUMP 0xbe785d;                   // -> wr_test122_else_102.
      F6 = F6 - F12;
.GLOBAL wr_test122_else_102.;
wr_test122_else_102.:
      DM(6, I3) = R6;
      F4 = F4 + F5;
      R0 = TRUNC F4;
      R12 = 0x0;
      F1 = FLOAT R0 BY R12;
      COMP(F4, F1);
      IF GE JUMP 0xbe786e;                   // -> wr_test122_else_103.
      R12 = 0x3f800000;                 // 1.0
      F1 = F1 - F12;
.GLOBAL wr_test122_else_103.;
wr_test122_else_103.:
      F4 = F4 - F1;
      R12 = 0x43800000;                 // 256.0
      F4 = F4 * F12;
      R12 = 0x0;
      F4 = MAX(F4, F12);
      R12 = 0x437fffbe;                 // 255.99899291992188
      F4 = MIN(F4, F12);
      R0 = TRUNC F4;
      R12 = 0x0;
      F1 = FLOAT R0 BY R12;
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
.GLOBAL wr_test122_fi_101.;
wr_test122_fi_101.:
      R5 = DM(45, I3);
      DM(45, I3) = R4;
      R6 = DM(49, I3);
      R7 = DM(0x2e55bc);
      F4 = F4 * F7, R7 = DM(22, I5);
      F5 = F5 * F7;
      F4 = F4 + F5, R7 = DM(23, I5);
      F6 = F6 * F7;
      F4 = F4 + F6;
      DM(49, I3) = R4;
      R5 = DM(9, I3);
      R0 = DM(10, I3);
      R0 = PASS R0;
      IF NE JUMP 0xbe78d4;                   // -> wr_test122_else_104.
      R0 = DM(11, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbe78c1;                   // -> wr_test122_else_105.
      R12 = 0x1;
      R0 = R0 - R12;
      DM(11, I3) = R0;
      JUMP 0xbe78d1;                         // -> wr_test122_fi_106.
.GLOBAL wr_test122_else_105.;
wr_test122_else_105.:
      R6 = DM(0x2e551c);
      F5 = F5 + F6;
      R12 = 0x3f800000;                 // 1.0
      COMP(F5, F12);
      IF LT JUMP 0xbe78d1;                   // -> wr_test122_else_107.
      R5 = 0x3f800000;                  // 1.0
      DM(10, I3) = R5;
.GLOBAL wr_test122_else_107.;
wr_test122_else_107.:
.GLOBAL wr_test122_fi_106.;
wr_test122_fi_106.:
      JUMP 0xbe78e0;                         // -> wr_test122_fi_108.
.GLOBAL wr_test122_else_104.;
wr_test122_else_104.:
      R6 = DM(0x2e552c);
      F6 = F6 - F5, R7 = DM(-18, I5);
      F6 = F6 * F7;
      F5 = F5 + F6, R6 = DM(-16, I5);
      F5 = MAX(F5, F6);
.GLOBAL wr_test122_fi_108.;
wr_test122_fi_108.:
      DM(9, I3) = R5;
      F5 = F5 * F14;
      F4 = F4 * F5;
      DM(7, I3) = R4;
      R14 = DM(0x2e5508);
      R14 = PASS R14;
      IF NE JUMP 0xbe7907;                   // -> wr_test122_else_109.
      R5 = DM(1, I3);
      DM(2, I3) = R5;
      R5 = DM(0, I3);
      R6 = DM(0x2e54f0);
      F6 = F5 + F6;
      R12 = 0x3f800000;                 // 1.0
      COMP(F6, F12);
      IF LT JUMP 0xbe7900;                   // -> wr_test122_else_110.
      F6 = F6 - F12;
.GLOBAL wr_test122_else_110.;
wr_test122_else_110.:
      DM(0, I3) = R6;
      R4 = 0x0;                         // 0.0
      JUMP 0xbe795c;                         // -> wr_test122_fi_111.
.GLOBAL wr_test122_else_109.;
wr_test122_else_109.:
      F4 = F4 * F11, R5 = DM(1, I3);
      R6 = DM(2, I3);
      DM(2, I3) = R5;
      F5 = F5 + F6, R6 = DM(-23, I5);
      F5 = F5 * F6;
      F4 = F4 + F5, R5 = DM(0, I3);
      R6 = DM(0x2e54f0);
      F6 = F5 + F6;
      R12 = 0x3f800000;                 // 1.0
      COMP(F6, F12);
      IF LT JUMP 0xbe7922;                   // -> wr_test122_else_112.
      F6 = F6 - F12;
.GLOBAL wr_test122_else_112.;
wr_test122_else_112.:
      DM(0, I3) = R6;
      F4 = F4 + F5;
      R0 = TRUNC F4;
      R12 = 0x0;
      F1 = FLOAT R0 BY R12;
      COMP(F4, F1);
      IF GE JUMP 0xbe7933;                   // -> wr_test122_else_113.
      R12 = 0x3f800000;                 // 1.0
      F1 = F1 - F12;
.GLOBAL wr_test122_else_113.;
wr_test122_else_113.:
      F4 = F4 - F1;
      R12 = 0x43800000;                 // 256.0
      F4 = F4 * F12;
      R12 = 0x0;
      F4 = MAX(F4, F12);
      R12 = 0x437fffbe;                 // 255.99899291992188
      F4 = MIN(F4, F12);
      R0 = TRUNC F4;
      R12 = 0x0;
      F1 = FLOAT R0 BY R12;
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
.GLOBAL wr_test122_fi_111.;
wr_test122_fi_111.:
      R5 = DM(44, I3);
      DM(44, I3) = R4;
      R6 = DM(48, I3);
      R7 = DM(0x2e55b0);
      F4 = F4 * F7, R7 = DM(19, I5);
      F5 = F5 * F7;
      F4 = F4 + F5, R7 = DM(20, I5);
      F6 = F6 * F7;
      F4 = F4 + F6;
      DM(48, I3) = R4;
      R5 = DM(3, I3);
      R0 = DM(4, I3);
      R0 = PASS R0;
      IF NE JUMP 0xbe7999;                   // -> wr_test122_else_114.
      R0 = DM(5, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbe7986;                   // -> wr_test122_else_115.
      R12 = 0x1;
      R0 = R0 - R12;
      DM(5, I3) = R0;
      JUMP 0xbe7996;                         // -> wr_test122_fi_116.
.GLOBAL wr_test122_else_115.;
wr_test122_else_115.:
      R6 = DM(0x2e54f4);
      F5 = F5 + F6;
      R12 = 0x3f800000;                 // 1.0
      COMP(F5, F12);
      IF LT JUMP 0xbe7996;                   // -> wr_test122_else_117.
      R5 = 0x3f800000;                  // 1.0
      DM(4, I3) = R5;
.GLOBAL wr_test122_else_117.;
wr_test122_else_117.:
.GLOBAL wr_test122_fi_116.;
wr_test122_fi_116.:
      JUMP 0xbe79a5;                         // -> wr_test122_fi_118.
.GLOBAL wr_test122_else_114.;
wr_test122_else_114.:
      R6 = DM(0x2e5504);
      F6 = F6 - F5, R7 = DM(-28, I5);
      F6 = F6 * F7;
      F5 = F5 + F6, R6 = DM(-26, I5);
      F5 = MAX(F5, F6);
.GLOBAL wr_test122_fi_118.;
wr_test122_fi_118.:
      DM(3, I3) = R5;
      R7 = DM(24, I3);
      R12 = 0x3f800000;                 // 1.0
      F6 = F12 - F5;
      F6 = F6 * F7;
      F5 = F5 + F6;
      F5 = F5 * F14;
      F4 = F4 * F5;
      DM(1, I3) = R4;
      F10 = PASS F4;
      R12 = 0x3eff64c1;                 // 0.4988155663013458
      F10 = F10 * F12;
      R13 = PASS R13;
      IF NE JUMP 0xbe79c0;                   // -> wr_test122_else_119.
      R10 = 0x0;                        // 0.0
.GLOBAL wr_test122_else_119.;
wr_test122_else_119.:
      DM(I4, M6) = F10;
      R9 = R9 - 1;
      IF NE JUMP 0xbe7696;                   // -> wr_test122_loop_78.
      JUMP 0xbe7d56;                         // -> wr_test122_fi_120.
.GLOBAL wr_test122_else_77.;
wr_test122_else_77.:
      R9 = 0x20;
.GLOBAL wr_test122_loop_121.;
wr_test122_loop_121.:
      R10 = 0x0;                        // 0.0
      R14 = DM(0x2e5580);
      R14 = PASS R14;
      IF NE JUMP 0xbe79ed;                   // -> wr_test122_else_122.
      R5 = DM(19, I3);
      DM(20, I3) = R5;
      R5 = DM(18, I3);
      R6 = DM(0x2e5568);
      F6 = F5 + F6;
      R12 = 0x3f800000;                 // 1.0
      COMP(F6, F12);
      IF LT JUMP 0xbe79e6;                   // -> wr_test122_else_123.
      F6 = F6 - F12;
.GLOBAL wr_test122_else_123.;
wr_test122_else_123.:
      DM(18, I3) = R6;
      R4 = 0x0;                         // 0.0
      JUMP 0xbe7a44;                         // -> wr_test122_fi_124.
.GLOBAL wr_test122_else_122.;
wr_test122_else_122.:
      R4 = 0x0;                         // 0.0
      F4 = F4 * F11, R5 = DM(19, I3);
      R6 = DM(20, I3);
      DM(20, I3) = R5;
      F5 = F5 + F6, R6 = DM(7, I5);
      F5 = F5 * F6;
      F4 = F4 + F5, R5 = DM(18, I3);
      R6 = DM(0x2e5568);
      F6 = F5 + F6;
      R12 = 0x3f800000;                 // 1.0
      COMP(F6, F12);
      IF LT JUMP 0xbe7a0a;                   // -> wr_test122_else_125.
      F6 = F6 - F12;
.GLOBAL wr_test122_else_125.;
wr_test122_else_125.:
      DM(18, I3) = R6;
      F4 = F4 + F5;
      R0 = TRUNC F4;
      R12 = 0x0;
      F1 = FLOAT R0 BY R12;
      COMP(F4, F1);
      IF GE JUMP 0xbe7a1b;                   // -> wr_test122_else_126.
      R12 = 0x3f800000;                 // 1.0
      F1 = F1 - F12;
.GLOBAL wr_test122_else_126.;
wr_test122_else_126.:
      F4 = F4 - F1;
      R12 = 0x43800000;                 // 256.0
      F4 = F4 * F12;
      R12 = 0x0;
      F4 = MAX(F4, F12);
      R12 = 0x437fffbe;                 // 255.99899291992188
      F4 = MIN(F4, F12);
      R0 = TRUNC F4;
      R12 = 0x0;
      F1 = FLOAT R0 BY R12;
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
.GLOBAL wr_test122_fi_124.;
wr_test122_fi_124.:
      R5 = DM(47, I3);
      DM(47, I3) = R4;
      R6 = DM(51, I3);
      R7 = DM(0x2e55d4);
      F4 = F4 * F7, R7 = DM(28, I5);
      F5 = F5 * F7;
      F4 = F4 + F5, R7 = DM(29, I5);
      F6 = F6 * F7;
      F4 = F4 + F6;
      DM(51, I3) = R4;
      R5 = DM(21, I3);
      R0 = DM(22, I3);
      R0 = PASS R0;
      IF NE JUMP 0xbe7a81;                   // -> wr_test122_else_127.
      R0 = DM(23, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbe7a6e;                   // -> wr_test122_else_128.
      R12 = 0x1;
      R0 = R0 - R12;
      DM(23, I3) = R0;
      JUMP 0xbe7a7e;                         // -> wr_test122_fi_129.
.GLOBAL wr_test122_else_128.;
wr_test122_else_128.:
      R6 = DM(0x2e556c);
      F5 = F5 + F6;
      R12 = 0x3f800000;                 // 1.0
      COMP(F5, F12);
      IF LT JUMP 0xbe7a7e;                   // -> wr_test122_else_130.
      R5 = 0x3f800000;                  // 1.0
      DM(22, I3) = R5;
.GLOBAL wr_test122_else_130.;
wr_test122_else_130.:
.GLOBAL wr_test122_fi_129.;
wr_test122_fi_129.:
      JUMP 0xbe7a8d;                         // -> wr_test122_fi_131.
.GLOBAL wr_test122_else_127.;
wr_test122_else_127.:
      R6 = DM(0x2e557c);
      F6 = F6 - F5, R7 = DM(2, I5);
      F6 = F6 * F7;
      F5 = F5 + F6, R6 = DM(4, I5);
      F5 = MAX(F5, F6);
.GLOBAL wr_test122_fi_131.;
wr_test122_fi_131.:
      DM(21, I3) = R5;
      R7 = DM(27, I3);
      R12 = 0x3f800000;                 // 1.0
      F6 = F12 - F5;
      F6 = F6 * F7;
      F5 = F5 + F6;
      F5 = F5 * F14;
      F4 = F4 * F5;
      DM(19, I3) = R4;
      R6 = DM(0x2e54bc);
      F4 = F4 * F6;
      F10 = F10 + F4, R14 = DM(-4, I5);
      R14 = PASS R14;
      IF NE JUMP 0xbe7ac1;                   // -> wr_test122_else_132.
      R5 = DM(13, I3);
      DM(14, I3) = R5;
      R5 = DM(12, I3);
      R6 = DM(0x2e5540);
      F6 = F5 + F6;
      R12 = 0x3f800000;                 // 1.0
      COMP(F6, F12);
      IF LT JUMP 0xbe7aba;                   // -> wr_test122_else_133.
      F6 = F6 - F12;
.GLOBAL wr_test122_else_133.;
wr_test122_else_133.:
      DM(12, I3) = R6;
      R4 = 0x0;                         // 0.0
      JUMP 0xbe7b1f;                         // -> wr_test122_fi_134.
.GLOBAL wr_test122_else_132.;
wr_test122_else_132.:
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
      F4 = F4 + F5, R5 = DM(12, I3);
      R6 = DM(0x2e5540);
      F6 = F5 + F6;
      R12 = 0x3f800000;                 // 1.0
      COMP(F6, F12);
      IF LT JUMP 0xbe7ae5;                   // -> wr_test122_else_135.
      F6 = F6 - F12;
.GLOBAL wr_test122_else_135.;
wr_test122_else_135.:
      DM(12, I3) = R6;
      F4 = F4 + F5;
      R0 = TRUNC F4;
      R12 = 0x0;
      F1 = FLOAT R0 BY R12;
      COMP(F4, F1);
      IF GE JUMP 0xbe7af6;                   // -> wr_test122_else_136.
      R12 = 0x3f800000;                 // 1.0
      F1 = F1 - F12;
.GLOBAL wr_test122_else_136.;
wr_test122_else_136.:
      F4 = F4 - F1;
      R12 = 0x43800000;                 // 256.0
      F4 = F4 * F12;
      R12 = 0x0;
      F4 = MAX(F4, F12);
      R12 = 0x437fffbe;                 // 255.99899291992188
      F4 = MIN(F4, F12);
      R0 = TRUNC F4;
      R12 = 0x0;
      F1 = FLOAT R0 BY R12;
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
.GLOBAL wr_test122_fi_134.;
wr_test122_fi_134.:
      R5 = DM(46, I3);
      DM(46, I3) = R4;
      R6 = DM(50, I3);
      R7 = DM(0x2e55c8);
      F4 = F4 * F7, R7 = DM(25, I5);
      F5 = F5 * F7;
      F4 = F4 + F5, R7 = DM(26, I5);
      F6 = F6 * F7;
      F4 = F4 + F6;
      DM(50, I3) = R4;
      R5 = DM(15, I3);
      R0 = DM(16, I3);
      R0 = PASS R0;
      IF NE JUMP 0xbe7b5c;                   // -> wr_test122_else_137.
      R0 = DM(17, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbe7b49;                   // -> wr_test122_else_138.
      R12 = 0x1;
      R0 = R0 - R12;
      DM(17, I3) = R0;
      JUMP 0xbe7b59;                         // -> wr_test122_fi_139.
.GLOBAL wr_test122_else_138.;
wr_test122_else_138.:
      R6 = DM(0x2e5544);
      F5 = F5 + F6;
      R12 = 0x3f800000;                 // 1.0
      COMP(F5, F12);
      IF LT JUMP 0xbe7b59;                   // -> wr_test122_else_140.
      R5 = 0x3f800000;                  // 1.0
      DM(16, I3) = R5;
.GLOBAL wr_test122_else_140.;
wr_test122_else_140.:
.GLOBAL wr_test122_fi_139.;
wr_test122_fi_139.:
      JUMP 0xbe7b68;                         // -> wr_test122_fi_141.
.GLOBAL wr_test122_else_137.;
wr_test122_else_137.:
      R6 = DM(0x2e5554);
      F6 = F6 - F5, R7 = DM(-8, I5);
      F6 = F6 * F7;
      F5 = F5 + F6, R6 = DM(-6, I5);
      F5 = MAX(F5, F6);
.GLOBAL wr_test122_fi_141.;
wr_test122_fi_141.:
      DM(15, I3) = R5;
      R7 = DM(26, I3);
      R12 = 0x3f800000;                 // 1.0
      F6 = F12 - F5;
      F6 = F6 * F7;
      F5 = F5 + F6;
      F5 = F5 * F14;
      F4 = F4 * F5;
      DM(13, I3) = R4;
      R6 = DM(0x2e54b8);
      F4 = F4 * F6;
      F10 = F10 + F4, R14 = DM(-14, I5);
      R14 = PASS R14;
      IF NE JUMP 0xbe7b9c;                   // -> wr_test122_else_142.
      R5 = DM(7, I3);
      DM(8, I3) = R5;
      R5 = DM(6, I3);
      R6 = DM(0x2e5518);
      F6 = F5 + F6;
      R12 = 0x3f800000;                 // 1.0
      COMP(F6, F12);
      IF LT JUMP 0xbe7b95;                   // -> wr_test122_else_143.
      F6 = F6 - F12;
.GLOBAL wr_test122_else_143.;
wr_test122_else_143.:
      DM(6, I3) = R6;
      R4 = 0x0;                         // 0.0
      JUMP 0xbe7c01;                         // -> wr_test122_fi_144.
.GLOBAL wr_test122_else_142.;
wr_test122_else_142.:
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
      F4 = F4 + F5, R5 = DM(6, I3);
      R6 = DM(0x2e5518);
      F6 = F5 + F6;
      R12 = 0x3f800000;                 // 1.0
      COMP(F6, F12);
      IF LT JUMP 0xbe7bc7;                   // -> wr_test122_else_145.
      F6 = F6 - F12;
.GLOBAL wr_test122_else_145.;
wr_test122_else_145.:
      DM(6, I3) = R6;
      F4 = F4 + F5;
      R0 = TRUNC F4;
      R12 = 0x0;
      F1 = FLOAT R0 BY R12;
      COMP(F4, F1);
      IF GE JUMP 0xbe7bd8;                   // -> wr_test122_else_146.
      R12 = 0x3f800000;                 // 1.0
      F1 = F1 - F12;
.GLOBAL wr_test122_else_146.;
wr_test122_else_146.:
      F4 = F4 - F1;
      R12 = 0x43800000;                 // 256.0
      F4 = F4 * F12;
      R12 = 0x0;
      F4 = MAX(F4, F12);
      R12 = 0x437fffbe;                 // 255.99899291992188
      F4 = MIN(F4, F12);
      R0 = TRUNC F4;
      R12 = 0x0;
      F1 = FLOAT R0 BY R12;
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
.GLOBAL wr_test122_fi_144.;
wr_test122_fi_144.:
      R5 = DM(45, I3);
      DM(45, I3) = R4;
      R6 = DM(49, I3);
      R7 = DM(0x2e55bc);
      F4 = F4 * F7, R7 = DM(22, I5);
      F5 = F5 * F7;
      F4 = F4 + F5, R7 = DM(23, I5);
      F6 = F6 * F7;
      F4 = F4 + F6;
      DM(49, I3) = R4;
      R5 = DM(9, I3);
      R0 = DM(10, I3);
      R0 = PASS R0;
      IF NE JUMP 0xbe7c3e;                   // -> wr_test122_else_147.
      R0 = DM(11, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbe7c2b;                   // -> wr_test122_else_148.
      R12 = 0x1;
      R0 = R0 - R12;
      DM(11, I3) = R0;
      JUMP 0xbe7c3b;                         // -> wr_test122_fi_149.
.GLOBAL wr_test122_else_148.;
wr_test122_else_148.:
      R6 = DM(0x2e551c);
      F5 = F5 + F6;
      R12 = 0x3f800000;                 // 1.0
      COMP(F5, F12);
      IF LT JUMP 0xbe7c3b;                   // -> wr_test122_else_150.
      R5 = 0x3f800000;                  // 1.0
      DM(10, I3) = R5;
.GLOBAL wr_test122_else_150.;
wr_test122_else_150.:
.GLOBAL wr_test122_fi_149.;
wr_test122_fi_149.:
      JUMP 0xbe7c4a;                         // -> wr_test122_fi_151.
.GLOBAL wr_test122_else_147.;
wr_test122_else_147.:
      R6 = DM(0x2e552c);
      F6 = F6 - F5, R7 = DM(-18, I5);
      F6 = F6 * F7;
      F5 = F5 + F6, R6 = DM(-16, I5);
      F5 = MAX(F5, F6);
.GLOBAL wr_test122_fi_151.;
wr_test122_fi_151.:
      DM(9, I3) = R5;
      R7 = DM(25, I3);
      R12 = 0x3f800000;                 // 1.0
      F6 = F12 - F5;
      F6 = F6 * F7;
      F5 = F5 + F6;
      F5 = F5 * F14;
      F4 = F4 * F5;
      DM(7, I3) = R4;
      R6 = DM(0x2e54b4);
      F4 = F4 * F6;
      F10 = F10 + F4, R14 = DM(-24, I5);
      R14 = PASS R14;
      IF NE JUMP 0xbe7c7e;                   // -> wr_test122_else_152.
      R5 = DM(1, I3);
      DM(2, I3) = R5;
      R5 = DM(0, I3);
      R6 = DM(0x2e54f0);
      F6 = F5 + F6;
      R12 = 0x3f800000;                 // 1.0
      COMP(F6, F12);
      IF LT JUMP 0xbe7c77;                   // -> wr_test122_else_153.
      F6 = F6 - F12;
.GLOBAL wr_test122_else_153.;
wr_test122_else_153.:
      DM(0, I3) = R6;
      R4 = 0x0;                         // 0.0
      JUMP 0xbe7cea;                         // -> wr_test122_fi_154.
.GLOBAL wr_test122_else_152.;
wr_test122_else_152.:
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
      F4 = F4 + F5, R5 = DM(0, I3);
      R6 = DM(0x2e54f0);
      F6 = F5 + F6;
      R12 = 0x3f800000;                 // 1.0
      COMP(F6, F12);
      IF LT JUMP 0xbe7cb0;                   // -> wr_test122_else_155.
      F6 = F6 - F12;
.GLOBAL wr_test122_else_155.;
wr_test122_else_155.:
      DM(0, I3) = R6;
      F4 = F4 + F5;
      R0 = TRUNC F4;
      R12 = 0x0;
      F1 = FLOAT R0 BY R12;
      COMP(F4, F1);
      IF GE JUMP 0xbe7cc1;                   // -> wr_test122_else_156.
      R12 = 0x3f800000;                 // 1.0
      F1 = F1 - F12;
.GLOBAL wr_test122_else_156.;
wr_test122_else_156.:
      F4 = F4 - F1;
      R12 = 0x43800000;                 // 256.0
      F4 = F4 * F12;
      R12 = 0x0;
      F4 = MAX(F4, F12);
      R12 = 0x437fffbe;                 // 255.99899291992188
      F4 = MIN(F4, F12);
      R0 = TRUNC F4;
      R12 = 0x0;
      F1 = FLOAT R0 BY R12;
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
.GLOBAL wr_test122_fi_154.;
wr_test122_fi_154.:
      R5 = DM(44, I3);
      DM(44, I3) = R4;
      R6 = DM(48, I3);
      R7 = DM(0x2e55b0);
      F4 = F4 * F7, R7 = DM(19, I5);
      F5 = F5 * F7;
      F4 = F4 + F5, R7 = DM(20, I5);
      F6 = F6 * F7;
      F4 = F4 + F6;
      DM(48, I3) = R4;
      R5 = DM(3, I3);
      R0 = DM(4, I3);
      R0 = PASS R0;
      IF NE JUMP 0xbe7d27;                   // -> wr_test122_else_157.
      R0 = DM(5, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbe7d14;                   // -> wr_test122_else_158.
      R12 = 0x1;
      R0 = R0 - R12;
      DM(5, I3) = R0;
      JUMP 0xbe7d24;                         // -> wr_test122_fi_159.
.GLOBAL wr_test122_else_158.;
wr_test122_else_158.:
      R6 = DM(0x2e54f4);
      F5 = F5 + F6;
      R12 = 0x3f800000;                 // 1.0
      COMP(F5, F12);
      IF LT JUMP 0xbe7d24;                   // -> wr_test122_else_160.
      R5 = 0x3f800000;                  // 1.0
      DM(4, I3) = R5;
.GLOBAL wr_test122_else_160.;
wr_test122_else_160.:
.GLOBAL wr_test122_fi_159.;
wr_test122_fi_159.:
      JUMP 0xbe7d33;                         // -> wr_test122_fi_161.
.GLOBAL wr_test122_else_157.;
wr_test122_else_157.:
      R6 = DM(0x2e5504);
      F6 = F6 - F5, R7 = DM(-28, I5);
      F6 = F6 * F7;
      F5 = F5 + F6, R6 = DM(-26, I5);
      F5 = MAX(F5, F6);
.GLOBAL wr_test122_fi_161.;
wr_test122_fi_161.:
      DM(3, I3) = R5;
      R7 = DM(24, I3);
      R12 = 0x3f800000;                 // 1.0
      F6 = F12 - F5;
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
      IF NE JUMP 0xbe7d51;                   // -> wr_test122_else_162.
      R10 = 0x0;                        // 0.0
.GLOBAL wr_test122_else_162.;
wr_test122_else_162.:
      DM(I4, M6) = F10;
      R9 = R9 - 1;
      IF NE JUMP 0xbe79ca;                   // -> wr_test122_loop_121.
.GLOBAL wr_test122_fi_120.;
wr_test122_fi_120.:
      JUMP 0xbe849d;                         // -> wr_test122_fi_163.
.GLOBAL wr_test122_else_76.;
wr_test122_else_76.:
      R9 = 0x20;
.GLOBAL wr_test122_loop_164.;
wr_test122_loop_164.:
      R10 = 0x0;                        // 0.0
      R4 = 0x0;                         // 0.0
      F4 = F4 * F11, R5 = DM(19, I3);
      R6 = DM(20, I3);
      DM(20, I3) = R5;
      F5 = F5 + F6, R6 = DM(7, I5);
      F5 = F5 * F6;
      F4 = F4 + F5, R5 = DM(18, I3);
      R6 = DM(0x2e5568);
      F6 = F5 + F6;
      R12 = 0x3f800000;                 // 1.0
      COMP(F6, F12);
      IF LT JUMP 0xbe7d7a;                   // -> wr_test122_else_165.
      F6 = F6 - F12;
.GLOBAL wr_test122_else_165.;
wr_test122_else_165.:
      DM(18, I3) = R6;
      F4 = F4 + F5, R8 = DM(13, I5);
      R12 = 0x0;
      COMP(R8, R12);
      IF NE JUMP 0xbe7d92;                   // -> wr_test122_else_166.
      F15 = PASS F4;
      I12 = 0xbe7d8c;                        // return address - 1: wr_test122_ret_167. - 1
      JUMP 0xbe88d1; // legacy sinw
.GLOBAL wr_test122_ret_167.;
wr_test122_ret_167.:
      F4 = PASS F15;
      JUMP 0xbe7eb1;                         // -> wr_test122_fi_168.
.GLOBAL wr_test122_else_166.;
wr_test122_else_166.:
      R12 = 0x4;
      COMP(R8, R12);
      IF NE JUMP 0xbe7da9;                   // -> wr_test122_else_169.
      F15 = PASS F4;
      I12 = 0xbe7d9f;                        // return address - 1: wr_test122_ret_170. - 1
      JUMP 0xbe88d1; // legacy sinw
.GLOBAL wr_test122_ret_170.;
wr_test122_ret_170.:
      F4 = PASS F15;
      R12 = 0x0;                        // 0.0
      F4 = MAX(F4, F12);
      JUMP 0xbe7eb1;                         // -> wr_test122_fi_171.
.GLOBAL wr_test122_else_169.;
wr_test122_else_169.:
      R12 = 0x5;
      COMP(R8, R12);
      IF NE JUMP 0xbe7dc2;                   // -> wr_test122_else_172.
      F15 = PASS F4;
      I12 = 0xbe7db6;                        // return address - 1: wr_test122_ret_173. - 1
      JUMP 0xbe88d1; // legacy sinw
.GLOBAL wr_test122_ret_173.;
wr_test122_ret_173.:
      F4 = PASS F15;
      R12 = 0x0;                        // 0.0
      F5 = F12 - F4;
      F4 = MAX(F4, F5);
      JUMP 0xbe7eb1;                         // -> wr_test122_fi_174.
.GLOBAL wr_test122_else_172.;
wr_test122_else_172.:
      R0 = TRUNC F4;
      R12 = 0x0;
      F1 = FLOAT R0 BY R12;
      COMP(F4, F1);
      IF GE JUMP 0xbe7dd0;                   // -> wr_test122_else_175.
      R12 = 0x3f800000;                 // 1.0
      F1 = F1 - F12;
.GLOBAL wr_test122_else_175.;
wr_test122_else_175.:
      F4 = F4 - F1;
      R12 = 0x1;
      COMP(R8, R12);
      IF NE JUMP 0xbe7df1;                   // -> wr_test122_else_176.
      R12 = 0x40000000;                 // 2.0
      F4 = F4 * F12;
      R12 = 0x3f800000;                 // 1.0
      F4 = F4 - F12;
      R12 = 0x0;                        // 0.0
      F5 = F12 - F4;
      F4 = MAX(F4, F5);
      R12 = 0x40000000;                 // 2.0
      F4 = F4 * F12;
      R12 = 0x3f800000;                 // 1.0
      F4 = F12 - F4;
      JUMP 0xbe7eb1;                         // -> wr_test122_fi_177.
.GLOBAL wr_test122_else_176.;
wr_test122_else_176.:
      R12 = 0x2;
      COMP(R8, R12);
      IF NE JUMP 0xbe7e02;                   // -> wr_test122_else_178.
      R12 = 0x40000000;                 // 2.0
      F4 = F4 * F12;
      R12 = 0x3f800000;                 // 1.0
      F4 = F4 - F12;
      JUMP 0xbe7eb1;                         // -> wr_test122_fi_179.
.GLOBAL wr_test122_else_178.;
wr_test122_else_178.:
      R12 = 0x3;
      COMP(R8, R12);
      IF NE JUMP 0xbe7e1b;                   // -> wr_test122_else_180.
      R12 = 0x3f000000;                 // 0.5
      COMP(F4, F12);
      IF GE JUMP 0xbe7e15;                   // -> wr_test122_else_181.
      R4 = 0x3f800000;                  // 1.0
      JUMP 0xbe7e18;                         // -> wr_test122_fi_182.
.GLOBAL wr_test122_else_181.;
wr_test122_else_181.:
      R4 = -0x40800000;                 // -1.0
.GLOBAL wr_test122_fi_182.;
wr_test122_fi_182.:
      JUMP 0xbe7eb1;                         // -> wr_test122_fi_183.
.GLOBAL wr_test122_else_180.;
wr_test122_else_180.:
      R12 = 0x6;
      COMP(R8, R12);
      IF NE JUMP 0xbe7e34;                   // -> wr_test122_else_184.
      R12 = 0x3e800000;                 // 0.25
      COMP(F4, F12);
      IF GE JUMP 0xbe7e2e;                   // -> wr_test122_else_185.
      R4 = 0x3f800000;                  // 1.0
      JUMP 0xbe7e31;                         // -> wr_test122_fi_186.
.GLOBAL wr_test122_else_185.;
wr_test122_else_185.:
      R4 = -0x40800000;                 // -1.0
.GLOBAL wr_test122_fi_186.;
wr_test122_fi_186.:
      JUMP 0xbe7eb1;                         // -> wr_test122_fi_187.
.GLOBAL wr_test122_else_184.;
wr_test122_else_184.:
      R12 = 0x7;
      COMP(R8, R12);
      IF NE JUMP 0xbe7e4d;                   // -> wr_test122_else_188.
      R12 = 0x3e000000;                 // 0.125
      COMP(F4, F12);
      IF GE JUMP 0xbe7e47;                   // -> wr_test122_else_189.
      R4 = 0x3f800000;                  // 1.0
      JUMP 0xbe7e4a;                         // -> wr_test122_fi_190.
.GLOBAL wr_test122_else_189.;
wr_test122_else_189.:
      R4 = -0x40800000;                 // -1.0
.GLOBAL wr_test122_fi_190.;
wr_test122_fi_190.:
      JUMP 0xbe7eb1;                         // -> wr_test122_fi_191.
.GLOBAL wr_test122_else_188.;
wr_test122_else_188.:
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
      IF NE JUMP 0xbe7eb1;                   // -> wr_test122_else_192.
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
      R12 = 0x3f800000;                 // 1.0
      F4 = MIN(F4, F12);
.GLOBAL wr_test122_else_192.;
wr_test122_else_192.:
.GLOBAL wr_test122_fi_191.;
wr_test122_fi_191.:
.GLOBAL wr_test122_fi_187.;
wr_test122_fi_187.:
.GLOBAL wr_test122_fi_183.;
wr_test122_fi_183.:
.GLOBAL wr_test122_fi_179.;
wr_test122_fi_179.:
.GLOBAL wr_test122_fi_177.;
wr_test122_fi_177.:
.GLOBAL wr_test122_fi_174.;
wr_test122_fi_174.:
.GLOBAL wr_test122_fi_171.;
wr_test122_fi_171.:
.GLOBAL wr_test122_fi_168.;
wr_test122_fi_168.:
      R5 = DM(47, I3);
      DM(47, I3) = R4;
      R6 = DM(51, I3);
      R7 = DM(0x2e55d4);
      F4 = F4 * F7, R7 = DM(28, I5);
      F5 = F5 * F7;
      F4 = F4 + F5, R7 = DM(29, I5);
      F6 = F6 * F7;
      F4 = F4 + F6;
      DM(51, I3) = R4;
      R5 = DM(21, I3);
      R0 = DM(22, I3);
      R0 = PASS R0;
      IF NE JUMP 0xbe7eee;                   // -> wr_test122_else_193.
      R0 = DM(23, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbe7edb;                   // -> wr_test122_else_194.
      R12 = 0x1;
      R0 = R0 - R12;
      DM(23, I3) = R0;
      JUMP 0xbe7eeb;                         // -> wr_test122_fi_195.
.GLOBAL wr_test122_else_194.;
wr_test122_else_194.:
      R6 = DM(0x2e556c);
      F5 = F5 + F6;
      R12 = 0x3f800000;                 // 1.0
      COMP(F5, F12);
      IF LT JUMP 0xbe7eeb;                   // -> wr_test122_else_196.
      R5 = 0x3f800000;                  // 1.0
      DM(22, I3) = R5;
.GLOBAL wr_test122_else_196.;
wr_test122_else_196.:
.GLOBAL wr_test122_fi_195.;
wr_test122_fi_195.:
      JUMP 0xbe7efa;                         // -> wr_test122_fi_197.
.GLOBAL wr_test122_else_193.;
wr_test122_else_193.:
      R6 = DM(0x2e557c);
      F6 = F6 - F5, R7 = DM(2, I5);
      F6 = F6 * F7;
      F5 = F5 + F6, R6 = DM(4, I5);
      F5 = MAX(F5, F6);
.GLOBAL wr_test122_fi_197.;
wr_test122_fi_197.:
      DM(21, I3) = R5;
      R6 = DM(0x2e5588);
      R7 = DM(27, I3);
      F6 = F6 - F7;
      R12 = 0x3c2aaaab;                 // 0.010416666977107525
      F6 = MIN(F6, F12);
      R12 = -0x43d55555;                // -0.010416666977107525
      F6 = MAX(F6, F12);
      F7 = F7 + F6;
      DM(27, I3) = R7;
      R12 = 0x3f800000;                 // 1.0
      F6 = F12 - F5;
      F6 = F6 * F7;
      F5 = F5 + F6, R14 = DM(6, I5);
      F5 = F5 * F14;
      F4 = F4 * F5;
      DM(19, I3) = R4;
      R6 = DM(0x2e54bc);
      F4 = F4 * F6;
      F10 = F10 + F4;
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
      F4 = F4 + F5, R5 = DM(12, I3);
      R6 = DM(0x2e5540);
      F6 = F5 + F6;
      COMP(F6, F12);
      IF LT JUMP 0xbe7f42;                   // -> wr_test122_else_198.
      F6 = F6 - F12;
.GLOBAL wr_test122_else_198.;
wr_test122_else_198.:
      DM(12, I3) = R6;
      F4 = F4 + F5, R8 = DM(12, I5);
      R12 = 0x0;
      COMP(R8, R12);
      IF NE JUMP 0xbe7f5a;                   // -> wr_test122_else_199.
      F15 = PASS F4;
      I12 = 0xbe7f54;                        // return address - 1: wr_test122_ret_200. - 1
      JUMP 0xbe88d1; // legacy sinw
.GLOBAL wr_test122_ret_200.;
wr_test122_ret_200.:
      F4 = PASS F15;
      JUMP 0xbe8079;                         // -> wr_test122_fi_201.
.GLOBAL wr_test122_else_199.;
wr_test122_else_199.:
      R12 = 0x4;
      COMP(R8, R12);
      IF NE JUMP 0xbe7f71;                   // -> wr_test122_else_202.
      F15 = PASS F4;
      I12 = 0xbe7f67;                        // return address - 1: wr_test122_ret_203. - 1
      JUMP 0xbe88d1; // legacy sinw
.GLOBAL wr_test122_ret_203.;
wr_test122_ret_203.:
      F4 = PASS F15;
      R12 = 0x0;                        // 0.0
      F4 = MAX(F4, F12);
      JUMP 0xbe8079;                         // -> wr_test122_fi_204.
.GLOBAL wr_test122_else_202.;
wr_test122_else_202.:
      R12 = 0x5;
      COMP(R8, R12);
      IF NE JUMP 0xbe7f8a;                   // -> wr_test122_else_205.
      F15 = PASS F4;
      I12 = 0xbe7f7e;                        // return address - 1: wr_test122_ret_206. - 1
      JUMP 0xbe88d1; // legacy sinw
.GLOBAL wr_test122_ret_206.;
wr_test122_ret_206.:
      F4 = PASS F15;
      R12 = 0x0;                        // 0.0
      F5 = F12 - F4;
      F4 = MAX(F4, F5);
      JUMP 0xbe8079;                         // -> wr_test122_fi_207.
.GLOBAL wr_test122_else_205.;
wr_test122_else_205.:
      R0 = TRUNC F4;
      R12 = 0x0;
      F1 = FLOAT R0 BY R12;
      COMP(F4, F1);
      IF GE JUMP 0xbe7f98;                   // -> wr_test122_else_208.
      R12 = 0x3f800000;                 // 1.0
      F1 = F1 - F12;
.GLOBAL wr_test122_else_208.;
wr_test122_else_208.:
      F4 = F4 - F1;
      R12 = 0x1;
      COMP(R8, R12);
      IF NE JUMP 0xbe7fb9;                   // -> wr_test122_else_209.
      R12 = 0x40000000;                 // 2.0
      F4 = F4 * F12;
      R12 = 0x3f800000;                 // 1.0
      F4 = F4 - F12;
      R12 = 0x0;                        // 0.0
      F5 = F12 - F4;
      F4 = MAX(F4, F5);
      R12 = 0x40000000;                 // 2.0
      F4 = F4 * F12;
      R12 = 0x3f800000;                 // 1.0
      F4 = F12 - F4;
      JUMP 0xbe8079;                         // -> wr_test122_fi_210.
.GLOBAL wr_test122_else_209.;
wr_test122_else_209.:
      R12 = 0x2;
      COMP(R8, R12);
      IF NE JUMP 0xbe7fca;                   // -> wr_test122_else_211.
      R12 = 0x40000000;                 // 2.0
      F4 = F4 * F12;
      R12 = 0x3f800000;                 // 1.0
      F4 = F4 - F12;
      JUMP 0xbe8079;                         // -> wr_test122_fi_212.
.GLOBAL wr_test122_else_211.;
wr_test122_else_211.:
      R12 = 0x3;
      COMP(R8, R12);
      IF NE JUMP 0xbe7fe3;                   // -> wr_test122_else_213.
      R12 = 0x3f000000;                 // 0.5
      COMP(F4, F12);
      IF GE JUMP 0xbe7fdd;                   // -> wr_test122_else_214.
      R4 = 0x3f800000;                  // 1.0
      JUMP 0xbe7fe0;                         // -> wr_test122_fi_215.
.GLOBAL wr_test122_else_214.;
wr_test122_else_214.:
      R4 = -0x40800000;                 // -1.0
.GLOBAL wr_test122_fi_215.;
wr_test122_fi_215.:
      JUMP 0xbe8079;                         // -> wr_test122_fi_216.
.GLOBAL wr_test122_else_213.;
wr_test122_else_213.:
      R12 = 0x6;
      COMP(R8, R12);
      IF NE JUMP 0xbe7ffc;                   // -> wr_test122_else_217.
      R12 = 0x3e800000;                 // 0.25
      COMP(F4, F12);
      IF GE JUMP 0xbe7ff6;                   // -> wr_test122_else_218.
      R4 = 0x3f800000;                  // 1.0
      JUMP 0xbe7ff9;                         // -> wr_test122_fi_219.
.GLOBAL wr_test122_else_218.;
wr_test122_else_218.:
      R4 = -0x40800000;                 // -1.0
.GLOBAL wr_test122_fi_219.;
wr_test122_fi_219.:
      JUMP 0xbe8079;                         // -> wr_test122_fi_220.
.GLOBAL wr_test122_else_217.;
wr_test122_else_217.:
      R12 = 0x7;
      COMP(R8, R12);
      IF NE JUMP 0xbe8015;                   // -> wr_test122_else_221.
      R12 = 0x3e000000;                 // 0.125
      COMP(F4, F12);
      IF GE JUMP 0xbe800f;                   // -> wr_test122_else_222.
      R4 = 0x3f800000;                  // 1.0
      JUMP 0xbe8012;                         // -> wr_test122_fi_223.
.GLOBAL wr_test122_else_222.;
wr_test122_else_222.:
      R4 = -0x40800000;                 // -1.0
.GLOBAL wr_test122_fi_223.;
wr_test122_fi_223.:
      JUMP 0xbe8079;                         // -> wr_test122_fi_224.
.GLOBAL wr_test122_else_221.;
wr_test122_else_221.:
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
      IF NE JUMP 0xbe8079;                   // -> wr_test122_else_225.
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
      R12 = 0x3f800000;                 // 1.0
      F4 = MIN(F4, F12);
.GLOBAL wr_test122_else_225.;
wr_test122_else_225.:
.GLOBAL wr_test122_fi_224.;
wr_test122_fi_224.:
.GLOBAL wr_test122_fi_220.;
wr_test122_fi_220.:
.GLOBAL wr_test122_fi_216.;
wr_test122_fi_216.:
.GLOBAL wr_test122_fi_212.;
wr_test122_fi_212.:
.GLOBAL wr_test122_fi_210.;
wr_test122_fi_210.:
.GLOBAL wr_test122_fi_207.;
wr_test122_fi_207.:
.GLOBAL wr_test122_fi_204.;
wr_test122_fi_204.:
.GLOBAL wr_test122_fi_201.;
wr_test122_fi_201.:
      R5 = DM(46, I3);
      DM(46, I3) = R4;
      R6 = DM(50, I3);
      R7 = DM(0x2e55c8);
      F4 = F4 * F7, R7 = DM(25, I5);
      F5 = F5 * F7;
      F4 = F4 + F5, R7 = DM(26, I5);
      F6 = F6 * F7;
      F4 = F4 + F6;
      DM(50, I3) = R4;
      R5 = DM(15, I3);
      R0 = DM(16, I3);
      R0 = PASS R0;
      IF NE JUMP 0xbe80b6;                   // -> wr_test122_else_226.
      R0 = DM(17, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbe80a3;                   // -> wr_test122_else_227.
      R12 = 0x1;
      R0 = R0 - R12;
      DM(17, I3) = R0;
      JUMP 0xbe80b3;                         // -> wr_test122_fi_228.
.GLOBAL wr_test122_else_227.;
wr_test122_else_227.:
      R6 = DM(0x2e5544);
      F5 = F5 + F6;
      R12 = 0x3f800000;                 // 1.0
      COMP(F5, F12);
      IF LT JUMP 0xbe80b3;                   // -> wr_test122_else_229.
      R5 = 0x3f800000;                  // 1.0
      DM(16, I3) = R5;
.GLOBAL wr_test122_else_229.;
wr_test122_else_229.:
.GLOBAL wr_test122_fi_228.;
wr_test122_fi_228.:
      JUMP 0xbe80c2;                         // -> wr_test122_fi_230.
.GLOBAL wr_test122_else_226.;
wr_test122_else_226.:
      R6 = DM(0x2e5554);
      F6 = F6 - F5, R7 = DM(-8, I5);
      F6 = F6 * F7;
      F5 = F5 + F6, R6 = DM(-6, I5);
      F5 = MAX(F5, F6);
.GLOBAL wr_test122_fi_230.;
wr_test122_fi_230.:
      DM(15, I3) = R5;
      R6 = DM(0x2e5560);
      R7 = DM(26, I3);
      F6 = F6 - F7;
      R12 = 0x3c2aaaab;                 // 0.010416666977107525
      F6 = MIN(F6, F12);
      R12 = -0x43d55555;                // -0.010416666977107525
      F6 = MAX(F6, F12);
      F7 = F7 + F6;
      DM(26, I3) = R7;
      R12 = 0x3f800000;                 // 1.0
      F6 = F12 - F5;
      F6 = F6 * F7;
      F5 = F5 + F6, R14 = DM(-4, I5);
      F5 = F5 * F14;
      F4 = F4 * F5;
      DM(13, I3) = R4;
      R6 = DM(0x2e54b8);
      F4 = F4 * F6;
      F10 = F10 + F4;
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
      F4 = F4 + F5, R5 = DM(6, I3);
      R6 = DM(0x2e5518);
      F6 = F5 + F6;
      COMP(F6, F12);
      IF LT JUMP 0xbe8111;                   // -> wr_test122_else_231.
      F6 = F6 - F12;
.GLOBAL wr_test122_else_231.;
wr_test122_else_231.:
      DM(6, I3) = R6;
      F4 = F4 + F5, R8 = DM(11, I5);
      R12 = 0x0;
      COMP(R8, R12);
      IF NE JUMP 0xbe8129;                   // -> wr_test122_else_232.
      F15 = PASS F4;
      I12 = 0xbe8123;                        // return address - 1: wr_test122_ret_233. - 1
      JUMP 0xbe88d1; // legacy sinw
.GLOBAL wr_test122_ret_233.;
wr_test122_ret_233.:
      F4 = PASS F15;
      JUMP 0xbe8248;                         // -> wr_test122_fi_234.
.GLOBAL wr_test122_else_232.;
wr_test122_else_232.:
      R12 = 0x4;
      COMP(R8, R12);
      IF NE JUMP 0xbe8140;                   // -> wr_test122_else_235.
      F15 = PASS F4;
      I12 = 0xbe8136;                        // return address - 1: wr_test122_ret_236. - 1
      JUMP 0xbe88d1; // legacy sinw
.GLOBAL wr_test122_ret_236.;
wr_test122_ret_236.:
      F4 = PASS F15;
      R12 = 0x0;                        // 0.0
      F4 = MAX(F4, F12);
      JUMP 0xbe8248;                         // -> wr_test122_fi_237.
.GLOBAL wr_test122_else_235.;
wr_test122_else_235.:
      R12 = 0x5;
      COMP(R8, R12);
      IF NE JUMP 0xbe8159;                   // -> wr_test122_else_238.
      F15 = PASS F4;
      I12 = 0xbe814d;                        // return address - 1: wr_test122_ret_239. - 1
      JUMP 0xbe88d1; // legacy sinw
.GLOBAL wr_test122_ret_239.;
wr_test122_ret_239.:
      F4 = PASS F15;
      R12 = 0x0;                        // 0.0
      F5 = F12 - F4;
      F4 = MAX(F4, F5);
      JUMP 0xbe8248;                         // -> wr_test122_fi_240.
.GLOBAL wr_test122_else_238.;
wr_test122_else_238.:
      R0 = TRUNC F4;
      R12 = 0x0;
      F1 = FLOAT R0 BY R12;
      COMP(F4, F1);
      IF GE JUMP 0xbe8167;                   // -> wr_test122_else_241.
      R12 = 0x3f800000;                 // 1.0
      F1 = F1 - F12;
.GLOBAL wr_test122_else_241.;
wr_test122_else_241.:
      F4 = F4 - F1;
      R12 = 0x1;
      COMP(R8, R12);
      IF NE JUMP 0xbe8188;                   // -> wr_test122_else_242.
      R12 = 0x40000000;                 // 2.0
      F4 = F4 * F12;
      R12 = 0x3f800000;                 // 1.0
      F4 = F4 - F12;
      R12 = 0x0;                        // 0.0
      F5 = F12 - F4;
      F4 = MAX(F4, F5);
      R12 = 0x40000000;                 // 2.0
      F4 = F4 * F12;
      R12 = 0x3f800000;                 // 1.0
      F4 = F12 - F4;
      JUMP 0xbe8248;                         // -> wr_test122_fi_243.
.GLOBAL wr_test122_else_242.;
wr_test122_else_242.:
      R12 = 0x2;
      COMP(R8, R12);
      IF NE JUMP 0xbe8199;                   // -> wr_test122_else_244.
      R12 = 0x40000000;                 // 2.0
      F4 = F4 * F12;
      R12 = 0x3f800000;                 // 1.0
      F4 = F4 - F12;
      JUMP 0xbe8248;                         // -> wr_test122_fi_245.
.GLOBAL wr_test122_else_244.;
wr_test122_else_244.:
      R12 = 0x3;
      COMP(R8, R12);
      IF NE JUMP 0xbe81b2;                   // -> wr_test122_else_246.
      R12 = 0x3f000000;                 // 0.5
      COMP(F4, F12);
      IF GE JUMP 0xbe81ac;                   // -> wr_test122_else_247.
      R4 = 0x3f800000;                  // 1.0
      JUMP 0xbe81af;                         // -> wr_test122_fi_248.
.GLOBAL wr_test122_else_247.;
wr_test122_else_247.:
      R4 = -0x40800000;                 // -1.0
.GLOBAL wr_test122_fi_248.;
wr_test122_fi_248.:
      JUMP 0xbe8248;                         // -> wr_test122_fi_249.
.GLOBAL wr_test122_else_246.;
wr_test122_else_246.:
      R12 = 0x6;
      COMP(R8, R12);
      IF NE JUMP 0xbe81cb;                   // -> wr_test122_else_250.
      R12 = 0x3e800000;                 // 0.25
      COMP(F4, F12);
      IF GE JUMP 0xbe81c5;                   // -> wr_test122_else_251.
      R4 = 0x3f800000;                  // 1.0
      JUMP 0xbe81c8;                         // -> wr_test122_fi_252.
.GLOBAL wr_test122_else_251.;
wr_test122_else_251.:
      R4 = -0x40800000;                 // -1.0
.GLOBAL wr_test122_fi_252.;
wr_test122_fi_252.:
      JUMP 0xbe8248;                         // -> wr_test122_fi_253.
.GLOBAL wr_test122_else_250.;
wr_test122_else_250.:
      R12 = 0x7;
      COMP(R8, R12);
      IF NE JUMP 0xbe81e4;                   // -> wr_test122_else_254.
      R12 = 0x3e000000;                 // 0.125
      COMP(F4, F12);
      IF GE JUMP 0xbe81de;                   // -> wr_test122_else_255.
      R4 = 0x3f800000;                  // 1.0
      JUMP 0xbe81e1;                         // -> wr_test122_fi_256.
.GLOBAL wr_test122_else_255.;
wr_test122_else_255.:
      R4 = -0x40800000;                 // -1.0
.GLOBAL wr_test122_fi_256.;
wr_test122_fi_256.:
      JUMP 0xbe8248;                         // -> wr_test122_fi_257.
.GLOBAL wr_test122_else_254.;
wr_test122_else_254.:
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
      IF NE JUMP 0xbe8248;                   // -> wr_test122_else_258.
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
      R12 = 0x3f800000;                 // 1.0
      F4 = MIN(F4, F12);
.GLOBAL wr_test122_else_258.;
wr_test122_else_258.:
.GLOBAL wr_test122_fi_257.;
wr_test122_fi_257.:
.GLOBAL wr_test122_fi_253.;
wr_test122_fi_253.:
.GLOBAL wr_test122_fi_249.;
wr_test122_fi_249.:
.GLOBAL wr_test122_fi_245.;
wr_test122_fi_245.:
.GLOBAL wr_test122_fi_243.;
wr_test122_fi_243.:
.GLOBAL wr_test122_fi_240.;
wr_test122_fi_240.:
.GLOBAL wr_test122_fi_237.;
wr_test122_fi_237.:
.GLOBAL wr_test122_fi_234.;
wr_test122_fi_234.:
      R5 = DM(45, I3);
      DM(45, I3) = R4;
      R6 = DM(49, I3);
      R7 = DM(0x2e55bc);
      F4 = F4 * F7, R7 = DM(22, I5);
      F5 = F5 * F7;
      F4 = F4 + F5, R7 = DM(23, I5);
      F6 = F6 * F7;
      F4 = F4 + F6;
      DM(49, I3) = R4;
      R5 = DM(9, I3);
      R0 = DM(10, I3);
      R0 = PASS R0;
      IF NE JUMP 0xbe8285;                   // -> wr_test122_else_259.
      R0 = DM(11, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbe8272;                   // -> wr_test122_else_260.
      R12 = 0x1;
      R0 = R0 - R12;
      DM(11, I3) = R0;
      JUMP 0xbe8282;                         // -> wr_test122_fi_261.
.GLOBAL wr_test122_else_260.;
wr_test122_else_260.:
      R6 = DM(0x2e551c);
      F5 = F5 + F6;
      R12 = 0x3f800000;                 // 1.0
      COMP(F5, F12);
      IF LT JUMP 0xbe8282;                   // -> wr_test122_else_262.
      R5 = 0x3f800000;                  // 1.0
      DM(10, I3) = R5;
.GLOBAL wr_test122_else_262.;
wr_test122_else_262.:
.GLOBAL wr_test122_fi_261.;
wr_test122_fi_261.:
      JUMP 0xbe8291;                         // -> wr_test122_fi_263.
.GLOBAL wr_test122_else_259.;
wr_test122_else_259.:
      R6 = DM(0x2e552c);
      F6 = F6 - F5, R7 = DM(-18, I5);
      F6 = F6 * F7;
      F5 = F5 + F6, R6 = DM(-16, I5);
      F5 = MAX(F5, F6);
.GLOBAL wr_test122_fi_263.;
wr_test122_fi_263.:
      DM(9, I3) = R5;
      R6 = DM(0x2e5538);
      R7 = DM(25, I3);
      F6 = F6 - F7;
      R12 = 0x3c2aaaab;                 // 0.010416666977107525
      F6 = MIN(F6, F12);
      R12 = -0x43d55555;                // -0.010416666977107525
      F6 = MAX(F6, F12);
      F7 = F7 + F6;
      DM(25, I3) = R7;
      R12 = 0x3f800000;                 // 1.0
      F6 = F12 - F5;
      F6 = F6 * F7;
      F5 = F5 + F6, R14 = DM(-14, I5);
      F5 = F5 * F14;
      F4 = F4 * F5;
      DM(7, I3) = R4;
      R6 = DM(0x2e54b4);
      F4 = F4 * F6;
      F10 = F10 + F4;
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
      F4 = F4 + F5, R5 = DM(0, I3);
      R6 = DM(0x2e54f0);
      F6 = F5 + F6;
      COMP(F6, F12);
      IF LT JUMP 0xbe82e7;                   // -> wr_test122_else_264.
      F6 = F6 - F12;
.GLOBAL wr_test122_else_264.;
wr_test122_else_264.:
      DM(0, I3) = R6;
      F4 = F4 + F5, R8 = DM(10, I5);
      R12 = 0x0;
      COMP(R8, R12);
      IF NE JUMP 0xbe82ff;                   // -> wr_test122_else_265.
      F15 = PASS F4;
      I12 = 0xbe82f9;                        // return address - 1: wr_test122_ret_266. - 1
      JUMP 0xbe88d1; // legacy sinw
.GLOBAL wr_test122_ret_266.;
wr_test122_ret_266.:
      F4 = PASS F15;
      JUMP 0xbe841e;                         // -> wr_test122_fi_267.
.GLOBAL wr_test122_else_265.;
wr_test122_else_265.:
      R12 = 0x4;
      COMP(R8, R12);
      IF NE JUMP 0xbe8316;                   // -> wr_test122_else_268.
      F15 = PASS F4;
      I12 = 0xbe830c;                        // return address - 1: wr_test122_ret_269. - 1
      JUMP 0xbe88d1; // legacy sinw
.GLOBAL wr_test122_ret_269.;
wr_test122_ret_269.:
      F4 = PASS F15;
      R12 = 0x0;                        // 0.0
      F4 = MAX(F4, F12);
      JUMP 0xbe841e;                         // -> wr_test122_fi_270.
.GLOBAL wr_test122_else_268.;
wr_test122_else_268.:
      R12 = 0x5;
      COMP(R8, R12);
      IF NE JUMP 0xbe832f;                   // -> wr_test122_else_271.
      F15 = PASS F4;
      I12 = 0xbe8323;                        // return address - 1: wr_test122_ret_272. - 1
      JUMP 0xbe88d1; // legacy sinw
.GLOBAL wr_test122_ret_272.;
wr_test122_ret_272.:
      F4 = PASS F15;
      R12 = 0x0;                        // 0.0
      F5 = F12 - F4;
      F4 = MAX(F4, F5);
      JUMP 0xbe841e;                         // -> wr_test122_fi_273.
.GLOBAL wr_test122_else_271.;
wr_test122_else_271.:
      R0 = TRUNC F4;
      R12 = 0x0;
      F1 = FLOAT R0 BY R12;
      COMP(F4, F1);
      IF GE JUMP 0xbe833d;                   // -> wr_test122_else_274.
      R12 = 0x3f800000;                 // 1.0
      F1 = F1 - F12;
.GLOBAL wr_test122_else_274.;
wr_test122_else_274.:
      F4 = F4 - F1;
      R12 = 0x1;
      COMP(R8, R12);
      IF NE JUMP 0xbe835e;                   // -> wr_test122_else_275.
      R12 = 0x40000000;                 // 2.0
      F4 = F4 * F12;
      R12 = 0x3f800000;                 // 1.0
      F4 = F4 - F12;
      R12 = 0x0;                        // 0.0
      F5 = F12 - F4;
      F4 = MAX(F4, F5);
      R12 = 0x40000000;                 // 2.0
      F4 = F4 * F12;
      R12 = 0x3f800000;                 // 1.0
      F4 = F12 - F4;
      JUMP 0xbe841e;                         // -> wr_test122_fi_276.
.GLOBAL wr_test122_else_275.;
wr_test122_else_275.:
      R12 = 0x2;
      COMP(R8, R12);
      IF NE JUMP 0xbe836f;                   // -> wr_test122_else_277.
      R12 = 0x40000000;                 // 2.0
      F4 = F4 * F12;
      R12 = 0x3f800000;                 // 1.0
      F4 = F4 - F12;
      JUMP 0xbe841e;                         // -> wr_test122_fi_278.
.GLOBAL wr_test122_else_277.;
wr_test122_else_277.:
      R12 = 0x3;
      COMP(R8, R12);
      IF NE JUMP 0xbe8388;                   // -> wr_test122_else_279.
      R12 = 0x3f000000;                 // 0.5
      COMP(F4, F12);
      IF GE JUMP 0xbe8382;                   // -> wr_test122_else_280.
      R4 = 0x3f800000;                  // 1.0
      JUMP 0xbe8385;                         // -> wr_test122_fi_281.
.GLOBAL wr_test122_else_280.;
wr_test122_else_280.:
      R4 = -0x40800000;                 // -1.0
.GLOBAL wr_test122_fi_281.;
wr_test122_fi_281.:
      JUMP 0xbe841e;                         // -> wr_test122_fi_282.
.GLOBAL wr_test122_else_279.;
wr_test122_else_279.:
      R12 = 0x6;
      COMP(R8, R12);
      IF NE JUMP 0xbe83a1;                   // -> wr_test122_else_283.
      R12 = 0x3e800000;                 // 0.25
      COMP(F4, F12);
      IF GE JUMP 0xbe839b;                   // -> wr_test122_else_284.
      R4 = 0x3f800000;                  // 1.0
      JUMP 0xbe839e;                         // -> wr_test122_fi_285.
.GLOBAL wr_test122_else_284.;
wr_test122_else_284.:
      R4 = -0x40800000;                 // -1.0
.GLOBAL wr_test122_fi_285.;
wr_test122_fi_285.:
      JUMP 0xbe841e;                         // -> wr_test122_fi_286.
.GLOBAL wr_test122_else_283.;
wr_test122_else_283.:
      R12 = 0x7;
      COMP(R8, R12);
      IF NE JUMP 0xbe83ba;                   // -> wr_test122_else_287.
      R12 = 0x3e000000;                 // 0.125
      COMP(F4, F12);
      IF GE JUMP 0xbe83b4;                   // -> wr_test122_else_288.
      R4 = 0x3f800000;                  // 1.0
      JUMP 0xbe83b7;                         // -> wr_test122_fi_289.
.GLOBAL wr_test122_else_288.;
wr_test122_else_288.:
      R4 = -0x40800000;                 // -1.0
.GLOBAL wr_test122_fi_289.;
wr_test122_fi_289.:
      JUMP 0xbe841e;                         // -> wr_test122_fi_290.
.GLOBAL wr_test122_else_287.;
wr_test122_else_287.:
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
      IF NE JUMP 0xbe841e;                   // -> wr_test122_else_291.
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
      R12 = 0x3f800000;                 // 1.0
      F4 = MIN(F4, F12);
.GLOBAL wr_test122_else_291.;
wr_test122_else_291.:
.GLOBAL wr_test122_fi_290.;
wr_test122_fi_290.:
.GLOBAL wr_test122_fi_286.;
wr_test122_fi_286.:
.GLOBAL wr_test122_fi_282.;
wr_test122_fi_282.:
.GLOBAL wr_test122_fi_278.;
wr_test122_fi_278.:
.GLOBAL wr_test122_fi_276.;
wr_test122_fi_276.:
.GLOBAL wr_test122_fi_273.;
wr_test122_fi_273.:
.GLOBAL wr_test122_fi_270.;
wr_test122_fi_270.:
.GLOBAL wr_test122_fi_267.;
wr_test122_fi_267.:
      R5 = DM(44, I3);
      DM(44, I3) = R4;
      R6 = DM(48, I3);
      R7 = DM(0x2e55b0);
      F4 = F4 * F7, R7 = DM(19, I5);
      F5 = F5 * F7;
      F4 = F4 + F5, R7 = DM(20, I5);
      F6 = F6 * F7;
      F4 = F4 + F6;
      DM(48, I3) = R4;
      R5 = DM(3, I3);
      R0 = DM(4, I3);
      R0 = PASS R0;
      IF NE JUMP 0xbe845b;                   // -> wr_test122_else_292.
      R0 = DM(5, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbe8448;                   // -> wr_test122_else_293.
      R12 = 0x1;
      R0 = R0 - R12;
      DM(5, I3) = R0;
      JUMP 0xbe8458;                         // -> wr_test122_fi_294.
.GLOBAL wr_test122_else_293.;
wr_test122_else_293.:
      R6 = DM(0x2e54f4);
      F5 = F5 + F6;
      R12 = 0x3f800000;                 // 1.0
      COMP(F5, F12);
      IF LT JUMP 0xbe8458;                   // -> wr_test122_else_295.
      R5 = 0x3f800000;                  // 1.0
      DM(4, I3) = R5;
.GLOBAL wr_test122_else_295.;
wr_test122_else_295.:
.GLOBAL wr_test122_fi_294.;
wr_test122_fi_294.:
      JUMP 0xbe8467;                         // -> wr_test122_fi_296.
.GLOBAL wr_test122_else_292.;
wr_test122_else_292.:
      R6 = DM(0x2e5504);
      F6 = F6 - F5, R7 = DM(-28, I5);
      F6 = F6 * F7;
      F5 = F5 + F6, R6 = DM(-26, I5);
      F5 = MAX(F5, F6);
.GLOBAL wr_test122_fi_296.;
wr_test122_fi_296.:
      DM(3, I3) = R5;
      R6 = DM(0x2e5510);
      R7 = DM(24, I3);
      F6 = F6 - F7;
      R12 = 0x3c2aaaab;                 // 0.010416666977107525
      F6 = MIN(F6, F12);
      R12 = -0x43d55555;                // -0.010416666977107525
      F6 = MAX(F6, F12);
      F7 = F7 + F6;
      DM(24, I3) = R7;
      R12 = 0x3f800000;                 // 1.0
      F6 = F12 - F5;
      F6 = F6 * F7;
      F5 = F5 + F6, R14 = DM(-24, I5);
      F5 = F5 * F14;
      F4 = F4 * F5;
      DM(1, I3) = R4;
      R6 = DM(0x2e54b0);
      F4 = F4 * F6;
      F10 = F10 + F4;
      R12 = 0x3eff64c1;                 // 0.4988155663013458
      F10 = F10 * F12;
      R13 = PASS R13;
      IF NE JUMP 0xbe8498;                   // -> wr_test122_else_297.
      R10 = 0x0;                        // 0.0
.GLOBAL wr_test122_else_297.;
wr_test122_else_297.:
      DM(I4, M6) = F10;
      R9 = R9 - 1;
      IF NE JUMP 0xbe7d5b;                   // -> wr_test122_loop_164.
.GLOBAL wr_test122_fi_163.;
wr_test122_fi_163.:

      R12 = DM(0x2dde9c);
.wr_a..end:
      .type wr_a.,STT_FUNC;
