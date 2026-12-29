.SECTION/PM seg_pmco;
.GLOBAL busfilters144.;
busfilters144.:
      DM(0x200e8aa8) = R9;
      R0 = I0;
      DM(0x200e8aac) = R0;
      R0 = 0x0;
      DM(0x200e8ab0) = R0;
.GLOBAL side.;
side.:
      R0 = DM(0x200e8aac);
      I0 = R0;
      R0 = DM(0x200e8aa8);
      I2 = R0;
      R0 = DM(0x200e8a8c);
      R0 = LSHIFT R0 BY 1;
      R1 = DM(0x200e8ab0);
      R12 = PASS R0;
      R0 = R12 + R1;
      R0 = LSHIFT R0 BY 7;
      R12 = 0x200aa800;
      R0 = R12 + R0;
      I3 = R0;
      R7 = DM(2, I2);
      R1 = LSHIFT R1 BY 7;
      R12 = PASS R7;
      R7 = R12 + R1;
      I4 = R7;
      I5 = R7;
      R4 = DM(6, I0);
      R0 = DM(1, I2);
      R0 = LSHIFT R0 BY 8;
      R0 = R0 OR R4;
      R1 = DM(6, I3);
      DM(6, I3) = R0;
      COMP(R0,R1);
      IF NE JUMP 0xbd4373;                   // -> reset.
      R1 = DM(31, I3);
      R1 = R1 + 1;
      R0 = DM(0x200e8aa4);
      COMP(R0,R1);
      IF EQ JUMP 0xbd4387;                   // -> kept.
.GLOBAL reset.;
reset.:
      R0 = 0x0;
      DM(0, I3) = R0;
      DM(1, I3) = R0;
      DM(2, I3) = R0;
      DM(3, I3) = R0;
      DM(4, I3) = R0;
      DM(5, I3) = R0;
      DM(8, I3) = R0;
      DM(9, I3) = R0;
      DM(30, I3) = R0;
.GLOBAL kept.;
kept.:
      R0 = DM(0x200e8aa4);
      DM(31, I3) = R0;
      DM(7, I3) = R4;
      R4 = DM(7, I0);
      R12 = 0x7f;
      R4 = R4 AND R12;
      R12 = 0x0;
      F4 = FLOAT R4 BY R12;
      R5 = DM(22, I0);
      R12 = 0x7f;
      R5 = R5 AND R12;
      R12 = 0x0;
      F5 = FLOAT R5 BY R12;
      R6 = DM(8, I0);
      R12 = 0x7f;
      R6 = R6 AND R12;
      R12 = 0x0;
      F6 = FLOAT R6 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F6 = F6 * F12;
      R12 = 0x0;                        // 0.0
      F4 = MAX(F4, F12);
      R12 = 0x42fe0000;                 // 127.0
      F4 = MIN(F4, F12);
      R0 = DM(30, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbd43c4;                   // -> wr_busfilters144_else_1.
      R2 = DM(11, I3);
      F4 = F4 - F2;
      R12 = 0x3e6147ae;                 // 0.2199999988079071
      F4 = F4 * F12;
      F4 = F4 + F2;
.GLOBAL wr_busfilters144_else_1.;
wr_busfilters144_else_1.:
      DM(11, I3) = R4;
      R0 = DM(30, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbd43d4;                   // -> wr_busfilters144_else_2.
      R2 = DM(12, I3);
      F5 = F5 - F2;
      R12 = 0x3e6147ae;                 // 0.2199999988079071
      F5 = F5 * F12;
      F5 = F5 + F2;
.GLOBAL wr_busfilters144_else_2.;
wr_busfilters144_else_2.:
      DM(12, I3) = R5;
      R0 = DM(30, I3);
      R0 = PASS R0;
      IF EQ JUMP 0xbd43e4;                   // -> wr_busfilters144_else_3.
      R2 = DM(13, I3);
      F6 = F6 - F2;
      R12 = 0x3e6147ae;                 // 0.2199999988079071
      F6 = F6 * F12;
      F6 = F6 + F2;
.GLOBAL wr_busfilters144_else_3.;
wr_busfilters144_else_3.:
      DM(13, I3) = R6;
      R0 = 0x1;
      DM(30, I3) = R0;
      R0 = DM(7, I3);
      R12 = 0xa;
      COMP(R0,R12);
      IF EQ JUMP 0xbd46d9;                   // -> acid.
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
      IF EQ JUMP 0xbd448b;                   // -> dual.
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
      JUMP 0xbd4494;                         // -> prepare.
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
      IF NE JUMP 0xbd4550;                   // -> wr_busfilters144_else_4.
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
.GLOBAL wr_busfilters144_else_4.;
wr_busfilters144_else_4.:
      DM(29, I3) = R9;
      R0 = DM(7, I3);
      R12 = 0x9;
      COMP(R0,R12);
      IF EQ JUMP 0xbd4632;                   // -> two.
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
      JUMP 0xbd4862;                         // -> filterdone.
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
      JUMP 0xbd4862;                         // -> filterdone.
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
      R12 = 0x3f800000;                 // 1.0
      F11 = F6 + F12;
      R12 = 0x4019999a;                 // 2.4000000953674316
      F11 = MIN(F11, F12);
      DM(28, I3) = R11;
      DM(27, I3) = R5;
      R13 = DM(0, I3);
      R1 = DM(1, I3);
      R2 = DM(2, I3);
      R3 = DM(3, I3);
      R0 = R13 OR R1;
      R0 = R0 OR R2;
      R0 = R0 OR R3;
      IF NE JUMP 0xbd47a7;                   // -> running.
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
      IF EQ JUMP 0xbd4862;                   // -> filterdone.
.GLOBAL running.;
running.:
      R7 = DM(27, I3);
      R14 = DM(28, I3);
      R15 = DM(13, I3);
      R12 = 0x3d6d9168;                 // 0.057999998331069946
      F15 = F15 * F12;
      F14 = F14 * F7;
      LCNTR = 32, DO acidlast UNTIL LCE;
      R5 = DM(I4,M6);
      R12 = 0x7f800000;
      R0 = R5 AND R12;
      COMP(R0,R12);
      IF EQ R5 = R5 - R5;
      R0 = 0x40800000;                  // 4.0
      F5 = CLIP F5 BY F0;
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
      R0 = 0x3fc00000;                  // 1.5
      F5 = CLIP F5 BY F0;
      F6 = F5 * F5;
      R12 = 0x3e17b426;                 // 0.14814814925193787
      F6 = F6 * F12;
      R12 = 0x3f800000;                 // 1.0
      F6 = F12 - F6;
      F5 = F5 * F6;
      R0 = 0x3f7ae148;                  // 0.9800000190734863
      F5 = CLIP F5 BY F0;
acidlast:
      DM(I5, M6) = F5;
      DM(0, I3) = R13;
      DM(1, I3) = R1;
      DM(2, I3) = R2;
      DM(3, I3) = R3;
      JUMP 0xbd4862;                         // -> filterdone.
.GLOBAL filterdone.;
filterdone.:
      R0 = DM(0x200e8ab0);
      R0 = R0 + 1;
      DM(0x200e8ab0) = R0;
      R12 = 0x2;
      COMP(R0,R12);
      IF LT JUMP 0xbd432d;                   // -> side.
      R9 = DM(0x200e8aa8);
      I2 = R9;
      R0 = DM(0x200e8aac);
      I0 = R0;
      R7 = DM(2, I2);
      JUMP 0xbf65c6;                    // return from stereo FLTR
.busfilters144..end:
      .type busfilters144.,STT_FUNC;
