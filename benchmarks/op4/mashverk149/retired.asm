.SECTION/PM seg_pmco;
.GLOBAL retired.;
retired.:
      R0 = DM(0x2ddfa8);
      I3 = R0;
      R0 = 0x0;
      R5 = 0x20;
.GLOBAL wr_retired_loop_1.;
wr_retired_loop_1.:
      DM(I3, M6) = F0;
      R5 = R5 - 1;
      IF NE JUMP 0xbe3692;                   // -> wr_retired_loop_1.
      JUMP 0xbe849d;                    // rendered silence
.retired..end:
      .type retired.,STT_FUNC;
