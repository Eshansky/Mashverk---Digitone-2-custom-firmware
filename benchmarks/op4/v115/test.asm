.SECTION/PM seg_pmco;
.GLOBAL test.;
test.:
      R12 = 0xf;
      COMP(R2,R12);
      R12 = 0xb;
      COMP(R2,R12);
      R12 = 0x11;
      COMP(R2,R12);
      R12 = 0x2e5200;
      R12 = 0xb;
      COMP(R0,R12);
.test..end:
      .type test.,STT_FUNC;
