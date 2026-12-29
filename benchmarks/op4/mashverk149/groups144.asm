.SECTION/PM seg_pmco;
.GLOBAL groups144.;
groups144.:
      JUMP 0xbf65d5;                         // -> start.
      JUMP 0xbf69d6;                         // -> postfx.
      JUMP 0xbf6964;                         // -> afterfilter.
      JUMP 0xbf691c;                         // -> direct.
      JUMP 0xbf6c3b;                         // -> next.
      JUMP 0xbf693c;                         // -> filterbus.
      JUMP 0xbf6984;                         // -> insert.
.GLOBAL start.;
start.:
      DM(0x200e8700) = R0;
      DM(0x200e8704) = R1;
      DM(0x200e870c) = R3;
      DM(0x200e8710) = R4;
      DM(0x200e8714) = R5;
      DM(0x200e8718) = R6;
      DM(0x200e871c) = R7;
      DM(0x200e8720) = R8;
      DM(0x200e8724) = R9;
      DM(0x200e8728) = R10;
      DM(0x200e872c) = R11;
      DM(0x200e8730) = R12;
      DM(0x200e8734) = R13;
      DM(0x200e8738) = R14;
      DM(0x200e873c) = R15;
      R2 = I0;
      DM(0x200e8740) = R2;
      R2 = I1;
      DM(0x200e8744) = R2;
      R2 = I2;
      DM(0x200e8748) = R2;
      R2 = I3;
      DM(0x200e874c) = R2;
      R2 = I4;
      DM(0x200e8750) = R2;
      R2 = I5;
      DM(0x200e8754) = R2;
      R2 = DM(0x200e8aa4);
      R2 = R2 + 1;
      DM(0x200e8aa4) = R2;
      R0 = DM(0x268a38);
      R12 = 0x1;
      R0 = R0 AND R12;
      R0 = LSHIFT R0 BY 11;
      R12 = 0x2c1908;
      R8 = R12 + R0;
      I1 = R8;
      R0 = DM(0, I1);
      R12 = 0xa54b44;
      R1 = LSHIFT R0 BY -8;
      R10 = -0x8;
      COMP(R1,R12);
      IF EQ JUMP 0xbf6650;                   // -> match.
      R10 = 0x0;
      R11 = 0xffffff;
      R1 = R0 AND R11;
      COMP(R1,R12);
      IF NE JUMP 0xbf678e;                   // -> reject.
.GLOBAL match.;
match.:
      R15 = 0xffff;
      R14 = 0xff0000;
      R13 = 0xa50000;
      R11 = 0x0;
      R0 = DM(1, I1);
      R0 = LSHIFT R0 BY R10;
      R1 = R0 AND R14;
      R1 = R1 XOR R13;
      R11 = R11 OR R1;
      R0 = R0 AND R15;
      R12 = 0x4;
      COMP(R0,R12);
      IF GT JUMP 0xbf678e;                   // -> reject.
      R9 = PASS R0;
      R12 = 0x1771;
      R6 = R12 + R9;
      R7 = PASS R6;
      R12 = 0x3;
      R4 = R9 * R12 (SSI);
      R0 = 0x200e8900;
      I4 = R0;
      R4 = PASS R4;
      IF NE JUMP 0xbf6680;                   // -> wr_groups144_else_1.
      JUMP 0xbf6709;                         // -> checksum.
.GLOBAL wr_groups144_else_1.;
wr_groups144_else_1.:
.GLOBAL row.;
row.:
      R0 = DM(2, I1);
      R0 = LSHIFT R0 BY R10;
      R1 = R0 AND R14;
      R1 = R1 XOR R13;
      R11 = R11 OR R1;
      R0 = R0 AND R15;
      R12 = PASS R6;
      R6 = R12 + R0, DM(I4,M6) = R0;
      R12 = PASS R7;
      R7 = R12 + R6;
      R0 = DM(3, I1);
      R0 = LSHIFT R0 BY R10;
      R1 = R0 AND R14;
      R1 = R1 XOR R13;
      R11 = R11 OR R1;
      R0 = R0 AND R15;
      R12 = PASS R6;
      R6 = R12 + R0, DM(I4,M6) = R0;
      R12 = PASS R7;
      R7 = R12 + R6;
      R0 = DM(4, I1);
      R0 = LSHIFT R0 BY R10;
      R1 = R0 AND R14;
      R1 = R1 XOR R13;
      R11 = R11 OR R1;
      R0 = R0 AND R15;
      R12 = PASS R6;
      R6 = R12 + R0, DM(I4,M6) = R0;
      R12 = PASS R7;
      R7 = R12 + R6;
      R0 = DM(5, I1);
      R0 = LSHIFT R0 BY R10;
      R1 = R0 AND R14;
      R1 = R1 XOR R13;
      R11 = R11 OR R1;
      R0 = R0 AND R15;
      R12 = PASS R6;
      R6 = R12 + R0, DM(I4,M6) = R0;
      R12 = PASS R7;
      R7 = R12 + R6;
      R0 = DM(6, I1);
      R0 = LSHIFT R0 BY R10;
      R1 = R0 AND R14;
      R1 = R1 XOR R13;
      R11 = R11 OR R1;
      R0 = R0 AND R15;
      R12 = PASS R6;
      R6 = R12 + R0, DM(I4,M6) = R0;
      R12 = PASS R7;
      R7 = R12 + R6;
      R0 = DM(7, I1);
      R0 = LSHIFT R0 BY R10;
      R1 = R0 AND R14;
      R1 = R1 XOR R13;
      R11 = R11 OR R1;
      R0 = R0 AND R15;
      R12 = PASS R6;
      R6 = R12 + R0, DM(I4,M6) = R0;
      R12 = PASS R7;
      R7 = R12 + R6;
      R0 = DM(16, I1);
      R0 = LSHIFT R0 BY R10;
      R1 = R0 AND R14;
      R1 = R1 XOR R13;
      R11 = R11 OR R1;
      R0 = R0 AND R15;
      R12 = PASS R6;
      R6 = R12 + R0, DM(I4,M6) = R0;
      R12 = PASS R7;
      R7 = R12 + R6;
      R0 = DM(17, I1);
      R0 = LSHIFT R0 BY R10;
      R1 = R0 AND R14;
      R1 = R1 XOR R13;
      R11 = R11 OR R1;
      R0 = R0 AND R15;
      R12 = PASS R6;
      R6 = R12 + R0, DM(I4,M6) = R0;
      R12 = PASS R7;
      R7 = R12 + R6;
      R12 = 0x40;
      R8 = R8 + R12;
      I1 = R8;
      R4 = R4 - 1;
      IF NE JUMP 0xbf6680;                   // -> row.
.GLOBAL checksum.;
checksum.:
      R0 = DM(2, I1);
      R0 = LSHIFT R0 BY R10;
      R1 = R0 AND R14;
      R1 = R1 XOR R13;
      R11 = R11 OR R1;
      R0 = R0 AND R15;
      R6 = R6 AND R15;
      COMP(R0,R6);
      IF NE JUMP 0xbf678e;                   // -> reject.
      R0 = DM(3, I1);
      R0 = LSHIFT R0 BY R10;
      R1 = R0 AND R14;
      R1 = R1 XOR R13;
      R11 = R11 OR R1;
      R0 = R0 AND R15;
      R7 = R7 AND R15;
      COMP(R0,R7);
      IF NE JUMP 0xbf678e;                   // -> reject.
      R11 = PASS R11;
      IF EQ JUMP 0xbf672c;                   // -> wr_groups144_else_2.
      JUMP 0xbf678e;                         // -> reject.
.GLOBAL wr_groups144_else_2.;
wr_groups144_else_2.:
      R9 = PASS R9;
      IF NE JUMP 0xbf6733;                   // -> wr_groups144_else_3.
      JUMP 0xbf6765;                         // -> publish.
.GLOBAL wr_groups144_else_3.;
wr_groups144_else_3.:
      R2 = 0x0;
      R3 = 0x0;
      R4 = PASS R9;
      R8 = 0x200e8900;
.GLOBAL validate.;
validate.:
      I1 = R8;
      R0 = DM(0, I1);
      R1 = DM(1, I1);
      R0 = PASS R0;
      IF NE JUMP 0xbf6748;                   // -> wr_groups144_else_4.
      JUMP 0xbf678e;                         // -> reject.
.GLOBAL wr_groups144_else_4.;
wr_groups144_else_4.:
      R2 = R2 OR R0;
      R12 = 0xf;
      COMP(R1,R12);
      IF GT JUMP 0xbf678e;                   // -> reject.
      R0 = 0x1;
      R0 = LSHIFT R0 BY R1;
      R5 = R3 AND R0;
      IF NE JUMP 0xbf678e;                   // -> reject.
      R3 = R3 OR R0;
      R12 = 0x60;
      R8 = R8 + R12;
      R4 = R4 - 1;
      IF NE JUMP 0xbf673b;                   // -> validate.
      R0 = R2 AND R3;
      IF NE JUMP 0xbf678e;                   // -> reject.
.GLOBAL publish.;
publish.:
      R0 = 0x0;
      DM(0x200e8a84) = R0;
      DM(0x200e8a80) = R9;
      R9 = PASS R9;
      IF NE JUMP 0xbf6774;                   // -> wr_groups144_else_5.
      JUMP 0xbf6c8b;                         // -> finish.
.GLOBAL wr_groups144_else_5.;
wr_groups144_else_5.:
      R0 = 0x200e8900;
      I1 = R0;
      R0 = 0x200e8780;
      I4 = R0;
      R12 = 0x18;
      R8 = R9 * R12 (SSI);
      LCNTR = R8, DO acceptend UNTIL LCE;
      R0 = DM(I1, M6);
acceptend:
      DM(I4, M6) = F0;
      JUMP 0xbf67ad;                         // -> process.
.GLOBAL reject.;
reject.:
      R0 = DM(0x200e8a84);
      R9 = DM(0x200e8a80);
      R9 = PASS R9;
      IF NE JUMP 0xbf679b;                   // -> wr_groups144_else_6.
      JUMP 0xbf6c8b;                         // -> finish.
.GLOBAL wr_groups144_else_6.;
wr_groups144_else_6.:
      R0 = R0 + 1;
      DM(0x200e8a84) = R0;
      R12 = 0x30;
      COMP(R0,R12);
      IF LT JUMP 0xbf67ad;                   // -> process.
      R0 = 0x0;
      DM(0x200e8a80) = R0;
      JUMP 0xbf6c8b;                         // -> finish.
.GLOBAL process.;
process.:
      R12 = 0x0;
      DM(0x200e8a88) = R12;
      DM(0x200e8a8c) = R12;
      R9 = 0x200e8300;
.GLOBAL sumgroup.;
sumgroup.:
      I2 = R9;
      R0 = DM(0x200e8a8c);
      R12 = 0x60;
      R1 = R0 * R12 (SSI);
      R12 = 0x200e8780;
      R1 = R12 + R1;
      I0 = R1;
      R8 = DM(0, I0);
      DM(0, I2) = R8;
      R7 = DM(1, I0);
      R12 = 0xf;
      R7 = R7 AND R12;
      DM(1, I2) = R7;
      R7 = LSHIFT R7 BY 8;
      R12 = 0x258f68;
      R7 = R12 + R7;
      DM(2, I2) = R7;
      R0 = DM(0x200e8a88);
      R0 = R0 OR R8;
      DM(0x200e8a88) = R0;
      R4 = DM(0x200e8a8c);
      R4 = PASS R4;
      IF NE JUMP 0xbf67ee;                   // -> wr_groups144_else_7.
      JUMP 0xbf680d;                         // -> firstsource.
.GLOBAL wr_groups144_else_7.;
wr_groups144_else_7.:
      R6 = 0x200e8300;
.GLOBAL seek.;
seek.:
      I3 = R6;
      R1 = DM(0, I3);
      COMP(R1,R8);
      IF EQ JUMP 0xbf6804;                   // -> repeat.
      R12 = 0x100;
      R6 = R12 + R6;
      R4 = R4 - 1;
      IF NE JUMP 0xbf67f1;                   // -> seek.
      JUMP 0xbf680d;                         // -> firstsource.
.GLOBAL repeat.;
repeat.:
      R6 = DM(2, I3);
      R8 = 0x1;
      R11 = 0x0;
      JUMP 0xbf6819;                         // -> copy.
.GLOBAL firstsource.;
firstsource.:
      R6 = 0x258f68;
      R11 = 0x0;
.GLOBAL scan.;
scan.:
      R12 = 0x1;
      R0 = R8 AND R12;
      IF EQ JUMP 0xbf6844;                   // -> advance.
.GLOBAL copy.;
copy.:
      I1 = R6;
      I4 = R7;
      R11 = PASS R11;
      IF EQ JUMP 0xbf6824;                   // -> wr_groups144_else_8.
      JUMP 0xbf6832;                         // -> add.
.GLOBAL wr_groups144_else_8.;
wr_groups144_else_8.:
      LCNTR = 64, DO copyend UNTIL LCE;
      R0 = DM(I1, M6);
copyend:
      DM(I4, M6) = F0;
      R11 = 0x1;
      JUMP 0xbf6844;                         // -> advance.
.GLOBAL add.;
add.:
      R0 = DM(I1, M6);
      LCNTR = 63, DO addend UNTIL LCE;
      R1 = DM(0, I4);
      F2 = F0 + F1, R0 = DM(I1,M6);
addend:
      DM(I4, M6) = F2;
      R1 = DM(0, I4);
      F2 = F0 + F1;
      DM(I4, M6) = F2;
.GLOBAL advance.;
advance.:
      R12 = 0x100;
      R6 = R12 + R6;
      R8 = LSHIFT R8 BY -1;
      R8 = PASS R8;
      IF EQ JUMP 0xbf6852;                   // -> wr_groups144_else_9.
      JUMP 0xbf6812;                         // -> scan.
.GLOBAL wr_groups144_else_9.;
wr_groups144_else_9.:
      R0 = DM(0x200e8a8c);
      R0 = R0 + 1;
      DM(0x200e8a8c) = R0;
      R1 = DM(0x200e8a80);
      R12 = 0x100;
      R9 = R9 + R12;
      COMP(R0,R1);
      IF LT JUMP 0xbf67b8;                   // -> sumgroup.
      R0 = 0x0;
      DM(0x200e8a8c) = R0;
      R9 = 0x200e8300;
.GLOBAL descriptor.;
descriptor.:
      I2 = R9;
      R7 = DM(2, I2);
      R0 = DM(0x200e8a8c);
      R12 = 0x60;
      R1 = R0 * R12 (SSI);
      R12 = 0x200e8780;
      R1 = R12 + R1;
      I0 = R1;
      R0 = DM(10, I0);
      R1 = DM(1, I2);
      R1 = LSHIFT R1 BY 8;
      R1 = R1 OR R0;
      R1 = R1 + 1;
      R3 = DM(27, I2);
      DM(27, I2) = R1;
      R4 = DM(62, I2);
      R5 = DM(0x200e8aa4);
      DM(62, I2) = R5;
      R4 = R4 + 1;
      COMP(R4,R5);
      IF NE JUMP 0xbf689a;                   // -> fresh.
      COMP(R1,R3);
      IF EQ JUMP 0xbf68ba;                   // -> same.
.GLOBAL fresh.;
fresh.:
      R0 = 0x0;
      DM(7, I2) = R0;
      DM(8, I2) = R0;
      DM(19, I2) = R0;
      DM(22, I2) = R0;
      DM(23, I2) = R0;
      DM(24, I2) = R0;
      DM(25, I2) = R0;
      DM(26, I2) = R0;
      DM(29, I2) = R0;
      DM(30, I2) = R0;
      DM(40, I2) = R0;
      DM(41, I2) = R0;
      DM(55, I2) = R0;
      DM(56, I2) = R0;
      DM(57, I2) = R0;
.GLOBAL same.;
same.:
      R0 = DM(2, I0);
      R12 = 0x7f;
      R0 = R0 AND R12;
      R12 = 0x40;
      COMP(R0,R12);
      IF EQ JUMP 0xbf68d8;                   // -> unity.
      R0 = LSHIFT R0 BY 5;
      R12 = 0x200ea000;
      R0 = R12 + R0;
      I1 = R0;
      R6 = DM(7, I1);
      R12 = 0x3dbf94b7;                 // 0.09354536980390549
      F6 = F6 * F12;
      JUMP 0xbf68db;                         // -> width.
.GLOBAL unity.;
unity.:
      R6 = 0x3f000000;                  // 0.5
.GLOBAL width.;
width.:
      R8 = DM(3, I0);
      R12 = 0x7f;
      R8 = R8 AND R12;
      R12 = -0x6;
      F8 = FLOAT R8 BY R12;
      F8 = F8 * F6;
      R11 = DM(7, I2);
      R13 = DM(8, I2);
      R12 = 0x3f000000;                 // 0.5
      COMP(F6,F12);
      IF NE JUMP 0xbf68f7;                   // -> tone.
      COMP(F8,F12);
      IF NE JUMP 0xbf68f7;                   // -> tone.
      JUMP 0xbf691c;                         // -> direct.
.GLOBAL tone.;
tone.:
      I1 = R7;
      I4 = R7;
      LCNTR = 32, DO toneend UNTIL LCE;
      R1 = DM(32, I1);
      R0 = DM(I1, M6);
      F2 = F0 + F1;
      F3 = F0 - F1;
      F2 = F2 * F6;
      F3 = F3 * F8;
      F0 = F2 + F3;
      F1 = F2 - F3;
      DM(32, I4) = R1;
toneend:
      DM(I4, M6) = F0;
.GLOBAL direct.;
direct.:
      R0 = DM(9, I0);
      R12 = 0x7f7f;
      R0 = R0 AND R12;
      R12 = 0x7f;
      R0 = R0 XOR R12;
      R1 = DM(19, I0);
      R3 = DM(20, I0);
      R1 = R1 OR R3;
      R3 = DM(21, I0);
      R1 = R1 OR R3;
      R12 = 0x7f00;
      R1 = R1 AND R12;
      R1 = R1 OR R0;
      R3 = 0x0;
      DM(0x200e8ad0) = R3;
      R1 = PASS R1;
      IF EQ JUMP 0xbf693c;                   // -> wr_groups144_else_10.
      JUMP 0xbc9600;                    // pre/post
.GLOBAL wr_groups144_else_10.;
wr_groups144_else_10.:
.GLOBAL filterbus.;
filterbus.:
      R0 = DM(6, I0);
      R12 = 0x8;
      COMP(R0,R12);
      IF LT JUMP 0xbf694d;                   // -> ordinary.
      R12 = 0xa;
      COMP(R0,R12);
      IF LE JUMP 0xbd4320;              // stereo FLTR
      JUMP 0xbf6964;                         // -> afterfilter.
.GLOBAL ordinary.;
ordinary.:
      R0 = PASS R0;
      IF EQ JUMP 0xbf6954;                   // -> wr_groups144_else_11.
      JUMP 0xbc8200;                    // filter
.GLOBAL wr_groups144_else_11.;
wr_groups144_else_11.:
      R1 = DM(7, I0);
      R12 = 0x7f;
      COMP(R1,R12);
      IF NE JUMP 0xbc8200;              // filter
      R1 = DM(22, I0);
      R3 = DM(8, I0);
      R1 = R1 OR R3;
      IF NE JUMP 0xbc8200;              // filter
.GLOBAL afterfilter.;
afterfilter.:
      R0 = DM(9, I0);
      R12 = 0x7f7f;
      R0 = R0 AND R12;
      R12 = 0x7f;
      R0 = R0 XOR R12;
      R1 = DM(19, I0);
      R3 = DM(20, I0);
      R1 = R1 OR R3;
      R3 = DM(21, I0);
      R1 = R1 OR R3;
      R12 = 0x7f00;
      R1 = R1 AND R12;
      R1 = R1 OR R0;
      R3 = 0x1;
      DM(0x200e8ad0) = R3;
      R1 = PASS R1;
      IF EQ JUMP 0xbf6984;                   // -> wr_groups144_else_12.
      JUMP 0xbc9600;                    // pre/post
.GLOBAL wr_groups144_else_12.;
wr_groups144_else_12.:
.GLOBAL insert.;
insert.:
      R12 = 0x7f;
      R0 = DM(11, I0);
      R0 = R0 AND R12;
      DM(11, I2) = R0;
      R0 = DM(12, I0);
      R0 = R0 AND R12;
      DM(12, I2) = R0;
      R0 = DM(13, I0);
      R0 = R0 AND R12;
      DM(13, I2) = R0;
      R0 = DM(14, I0);
      R0 = R0 AND R12;
      DM(14, I2) = R0;
      R0 = DM(15, I0);
      R0 = R0 AND R12;
      DM(15, I2) = R0;
      R0 = DM(16, I0);
      R0 = R0 AND R12;
      DM(16, I2) = R0;
      R0 = DM(17, I0);
      R0 = R0 AND R12;
      DM(17, I2) = R0;
      R0 = DM(18, I0);
      R0 = R0 AND R12;
      DM(18, I2) = R0;
      R0 = DM(10, I0);
      DM(28, I2) = R0;
      R1 = DM(11, I0);
      DM(31, I2) = R1;
      R12 = 0x0;
      COMP(R0,R12);
      IF EQ JUMP 0xbf6ba8;                   // -> level.
      R12 = 0x5;
      COMP(R0,R12);
      IF EQ JUMP 0xbf6ba8;                   // -> level.
      R12 = 0x8;
      COMP(R0,R12);
      IF EQ JUMP 0xbf69e3;                   // -> comp.
      IF GT JUMP 0xbf6ba8;                   // -> level.
      DM(0x200e8a94) = R9;
      R0 = I0;
      DM(0x200e8a98) = R0;
      JUMP 0xbd6e30;                    // insert
.GLOBAL postfx.;
postfx.:
      R9 = DM(0x200e8a94);
      I2 = R9;
      R0 = DM(0x200e8a98);
      I0 = R0;
      JUMP 0xbf6ba8;                         // -> level.
.GLOBAL comp.;
comp.:
      R8 = DM(18, I2);
      R8 = PASS R8;
      IF NE JUMP 0xbf69ec;                   // -> wr_groups144_else_13.
      JUMP 0xbf6ba8;                         // -> level.
.GLOBAL wr_groups144_else_13.;
wr_groups144_else_13.:
      R12 = 0x0;
      F8 = FLOAT R8 BY R12;
      R12 = 0x3c010204;                 // 0.007874015718698502
      F8 = F8 * F12;
      DM(19, I2) = R8;
      I4 = R7;
      R12 = 0x80;
      R0 = R12 + R7;
      I3 = R0;
      R0 = 0x1;
      DM(40, I2) = R0;
.GLOBAL solo.;
solo.:
      R0 = DM(15, I2);
      R0 = LSHIFT R0 BY 5;
      R12 = 0x200ea000;
      R0 = R12 + R0;
      I1 = R0;
      R4 = DM(4, I1);
      R6 = 0x0;
      R0 = I4;
      I1 = R0;
      R2 = DM(23, I2);
      R4 = PASS R4;
      IF NE JUMP 0xbf6a1e;                   // -> wr_comp143_else_3.
      R2 = 0x0;
.GLOBAL wr_comp143_else_3.;
wr_comp143_else_3.:
      LCNTR = 32, DO peak0 UNTIL LCE;
      R5 = DM(I1, M6);
      R12 = 0x7f800000;
      R0 = R5 AND R12;
      COMP(R0,R12);
      IF EQ R5 = R5 - R5;
      F3 = F5 - F2;
      F0 = F3 * F4;
      F2 = F2 + F0;
      F3 = ABS F3;
peak0:
      F6 = MAX(F6, F3);
      DM(23, I2) = R2;
      R0 = DM(40, I2);
      R0 = PASS R0;
      IF NE JUMP 0xbf6a4a;                   // -> wr_comp143_else_4.
      JUMP 0xbf6a75;                         // -> detected.
.GLOBAL wr_comp143_else_4.;
wr_comp143_else_4.:
      R2 = DM(24, I2);
      R4 = PASS R4;
      IF NE JUMP 0xbf6a52;                   // -> wr_comp143_else_5.
      R2 = 0x0;
.GLOBAL wr_comp143_else_5.;
wr_comp143_else_5.:
      LCNTR = 32, DO peak1 UNTIL LCE;
      R5 = DM(I3, M6);
      R12 = 0x7f800000;
      R0 = R5 AND R12;
      COMP(R0,R12);
      IF EQ R5 = R5 - R5;
      F3 = F5 - F2;
      F0 = F3 * F4;
      F2 = F2 + F0;
      F3 = ABS F3;
peak1:
      F6 = MAX(F6, F3);
      DM(24, I2) = R2;
.GLOBAL detected.;
detected.:
      R12 = 0x39800000;                 // 0.000244140625
      F6 = MAX(F6, F12);
      R12 = 0x3f800000;
      R6 = R6 - R12;
      R12 = 0x7fffff;
      R2 = R6 AND R12;
      R12 = -0x17;
      F2 = FLOAT R2 BY R12;
      R12 = 0x3f800000;                 // 1.0
      F3 = F12 - F2;
      F3 = F2 * F3;
      R12 = 0x3eb020c5;                 // 0.3440000116825104
      F3 = F3 * F12;
      R12 = -0x17;
      F6 = FLOAT R6 BY R12;
      F6 = F6 + F3;
      R0 = DM(11, I2);
      R0 = LSHIFT R0 BY 5;
      R12 = 0x200ea000;
      R0 = R12 + R0;
      I1 = R0;
      R1 = DM(0, I1);
      F6 = F6 - F1;
      R12 = 0x0;
      F6 = MAX(F6, F12);
      R0 = DM(12, I2);
      R0 = LSHIFT R0 BY 5;
      R12 = 0x200ea000;
      R0 = R12 + R0;
      I1 = R0;
      R1 = DM(1, I1);
      F6 = F6 * F1;
      R0 = DM(16, I2);
      R0 = LSHIFT R0 BY 5;
      R0 = R12 + R0;
      I1 = R0;
      R1 = DM(5, I1);
      F6 = MIN(F6, F1);
      R12 = 0x17;
      R1 = FIX F6 BY R12;
      R12 = 0x7fffff;
      R2 = R1 AND R12;
      R12 = -0x17;
      F2 = FLOAT R2 BY R12;
      R12 = 0x3f800000;                 // 1.0
      F3 = F12 - F2;
      F3 = F2 * F3;
      R12 = 0x3eb020c5;                 // 0.3440000116825104
      F3 = F3 * F12;
      F6 = F6 + F3;
      R12 = 0x17;
      R1 = FIX F6 BY R12;
      R12 = 0x3f800000;
      R1 = R12 - R1;
      F7 = F12 - F1;
      R6 = DM(22, I2);
      R0 = DM(13, I2);
      R0 = LSHIFT R0 BY 5;
      R12 = 0x200ea000;
      R0 = R12 + R0;
      I1 = R0;
      R10 = DM(2, I1);
      R0 = DM(14, I2);
      R0 = LSHIFT R0 BY 5;
      R0 = R12 + R0;
      I1 = R0;
      R1 = DM(3, I1);
      COMP(F7,F6);
      IF LT R10 = PASS R1;
      R0 = DM(17, I2);
      R0 = LSHIFT R0 BY 5;
      R12 = 0x200ea000;
      R0 = R12 + R0;
      I1 = R0;
      R13 = DM(6, I1);
      R11 = DM(25, I2);
      R11 = PASS R11;
      IF NE JUMP 0xbf6b20;                   // -> wr_comp143_else_6.
      R11 = 0x3f800000;                 // 1.0
.GLOBAL wr_comp143_else_6.;
wr_comp143_else_6.:
      F13 = F13 - F11;
      R12 = 0x3d000000;                 // 0.03125
      F13 = F13 * F12;
      R8 = DM(19, I2);
      R0 = DM(2, I2);
      I1 = R0;
      I4 = R0;
      R12 = 0x80;
      R0 = R12 + R0;
      I3 = R0;
      I5 = R0;
      R15 = 0x3f800000;                 // 1.0
      R4 = 0x40800000;                  // 4.0
      LCNTR = 32, DO gainend UNTIL LCE;
      F1 = F7 - F6, R2 = DM(I3,M6);
      F1 = F1 * F10, R5 = DM(I1,M6);
      F6 = F6 + F1;
      F3 = F15 - F6;
      F11 = F11 + F13;
      F3 = F3 * F11;
      F0 = F3 * F2;
      F0 = F0 - F2;
      F0 = F0 * F8;
      F2 = F0 + F2;
      F2 = CLIP F2 BY F4;
      F0 = F3 * F5, DM(I5,M6) = R2;
      F0 = F0 - F5;
      F0 = F0 * F8;
      F5 = F0 + F5;
      F5 = CLIP F5 BY F4;
gainend:
      DM(I4, M6) = F5;
      DM(22, I2) = R6;
      DM(25, I2) = R11;
      F0 = F6 * F8;
      R12 = 0x3f800000;                 // 1.0
      F0 = F12 - F0;
      R12 = 0x3d800000;                 // 0.0625
      F0 = MAX(F0, F12);
      R12 = 0x3f800000;
      R0 = R12 - R0;
      R12 = 0x100000;
      R0 = R12 + R0;
      R6 = LSHIFT R0 BY -21;
      R12 = 0xf;
      R6 = MIN(R6, R12);
      R12 = 0x0;
      R6 = MAX(R6, R12);
      R5 = DM(1, I2);
      R5 = LSHIFT R5 BY 2;
      R12 = 0x200e9700;
      R5 = R12 + R5;
      I1 = R5;
      R0 = DM(0, I1);
      R6 = MAX(R6, R0);
      DM(0, I1) = R6;
.GLOBAL level.;
level.:
      R7 = DM(2, I2);
      R6 = DM(4, I0);
      R8 = DM(5, I0);
      R12 = 0x3f01;
      R6 = MIN(R6, R12);
      R12 = 0x0;
      F6 = FLOAT R6 BY R12;
      R12 = 0x38bea672;                 // 9.09090886125341e-05
      F6 = F6 * F12;
      R12 = 0x3f01;
      R8 = MIN(R8, R12);
      R12 = 0x0;
      F8 = FLOAT R8 BY R12;
      R12 = 0x38bea672;                 // 9.09090886125341e-05
      F8 = F8 * F12;
      R10 = DM(55, I2);
      R11 = DM(56, I2);
      DM(55, I2) = R6;
      DM(56, I2) = R8;
      R0 = DM(57, I2);
      R1 = 0x1;
      DM(57, I2) = R1;
      R0 = PASS R0;
      IF NE JUMP 0xbf6bdb;                   // -> wr_groups144_else_14.
      JUMP 0xbf6c09;                         // -> stable.
.GLOBAL wr_groups144_else_14.;
wr_groups144_else_14.:
      COMP(R10,R6);
      IF NE JUMP 0xbf6be3;                   // -> moving.
      COMP(R11,R8);
      IF EQ JUMP 0xbf6c09;                   // -> stable.
.GLOBAL moving.;
moving.:
      I1 = R7;
      I4 = R7;
      F6 = F6 - F10;
      F8 = F8 - F11;
      R12 = 0x3d000000;                 // 0.03125
      F6 = F6 * F12;
      F8 = F8 * F12;
      LCNTR = 32, DO movend UNTIL LCE;
      F10 = F10 + F6;
      R1 = DM(32, I1);
      F11 = F11 + F8, R0 = DM(I1,M6);
      F0 = F0 * F10;
      F1 = F1 * F11;
      DM(32, I4) = R1;
movend:
      DM(I4, M6) = F0;
      JUMP 0xbf6c2d;                         // -> sends.
.GLOBAL stable.;
stable.:
      R12 = 0x3f800000;                 // 1.0
      COMP(R6,R12);
      IF NE JUMP 0xbf6c14;                   // -> trim.
      COMP(R8,R12);
      IF EQ JUMP 0xbf6c2d;                   // -> sends.
.GLOBAL trim.;
trim.:
      I1 = R7;
      I4 = R7;
      LCNTR = 32, DO trimend UNTIL LCE;
      R1 = DM(32, I1);
      R0 = DM(I1, M6);
      F1 = F1 * F8;
      F0 = F0 * F6;
      DM(32, I4) = R1;
trimend:
      DM(I4, M6) = F0;
.GLOBAL sends.;
sends.:
      R0 = DM(19, I0);
      R1 = DM(20, I0);
      R0 = R0 OR R1;
      R1 = DM(21, I0);
      R0 = R0 OR R1;
      R12 = 0x7f;
      R0 = R0 AND R12;
      IF NE JUMP 0xbc9e00;              // add sends
.GLOBAL next.;
next.:
      R0 = DM(0x200e8a8c);
      R0 = R0 + 1;
      DM(0x200e8a8c) = R0;
      R1 = DM(0x200e8a80);
      R12 = 0x100;
      R9 = R9 + R12;
      COMP(R0,R1);
      IF LT JUMP 0xbf686b;                   // -> descriptor.
      R8 = DM(0x200e8a88);
      R6 = 0x258f68;
      R11 = 0x0;
      R0 = 0x200e8b00;
      I5 = R0;
      R10 = 0x7fffffff;
.GLOBAL consume.;
consume.:
      R12 = 0x1;
      R0 = R8 AND R12;
      IF EQ JUMP 0xbf6c7c;                   // -> skipzero.
      I4 = R6;
      I1 = R6;
      R0 = 0x0;
      R1 = DM(I1, M6);
      LCNTR = 63, DO zeroend UNTIL LCE;
      R1 = R1 AND R10;
      R0 = MAX(R0,R1), R1 = DM(I1,M6);
zeroend:
      DM(I4, M6) = F11;
      R1 = R1 AND R10;
      R0 = MAX(R0,R1), DM(I4,M6) = R11;
      DM(0, I5) = R0;
.GLOBAL skipzero.;
skipzero.:
      R0 = DM(I5, M6);
      R12 = 0x100;
      R6 = R12 + R6;
      R8 = LSHIFT R8 BY -1;
      R8 = PASS R8;
      IF EQ JUMP 0xbf6c8b;                   // -> wr_groups144_else_15.
      JUMP 0xbf6c5c;                         // -> consume.
.GLOBAL wr_groups144_else_15.;
wr_groups144_else_15.:
.GLOBAL finish.;
finish.:
      R2 = DM(0x200e8740);
      I0 = R2;
      R2 = DM(0x200e8744);
      I1 = R2;
      R2 = DM(0x200e8748);
      I2 = R2;
      R2 = DM(0x200e874c);
      I3 = R2;
      R2 = DM(0x200e8750);
      I4 = R2;
      R2 = DM(0x200e8754);
      I5 = R2;
      R0 = DM(0x200e8700);
      R1 = DM(0x200e8704);
      R3 = DM(0x200e870c);
      R4 = DM(0x200e8710);
      R5 = DM(0x200e8714);
      R6 = DM(0x200e8718);
      R7 = DM(0x200e871c);
      R8 = DM(0x200e8720);
      R9 = DM(0x200e8724);
      R10 = DM(0x200e8728);
      R11 = DM(0x200e872c);
      R12 = DM(0x200e8730);
      R13 = DM(0x200e8734);
      R14 = DM(0x200e8738);
      R15 = DM(0x200e873c);
      R2 = DM(0x257980);
      JUMP 0x1c1ff2;                    // continue stock mix
.groups144..end:
      .type groups144.,STT_FUNC;
