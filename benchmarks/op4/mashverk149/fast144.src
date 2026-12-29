.SECTION/PM seg_pmco;
.GLOBAL fast144.;
fast144.:
      R0 = 0x0;
      R1 = 0x0;
      R2 = DM(0x25c5b4);
      R1 = R1 OR R2;
      R2 = DM(0x25c648);
      R0 = R0 OR R2;
      R2 = DM(0x25c6d8);
      R1 = R1 OR R2;
      R2 = DM(0x25c76c);
      R0 = R0 OR R2;
      R2 = DM(0x25c7fc);
      R1 = R1 OR R2;
      R2 = DM(0x25c890);
      R0 = R0 OR R2;
      R2 = DM(0x25c920);
      R1 = R1 OR R2;
      R2 = DM(0x25c9b4);
      R0 = R0 OR R2;
      R2 = DM(0x25ca44);
      R1 = R1 OR R2;
      R2 = DM(0x25cad8);
      R0 = R0 OR R2;
      R2 = DM(0x25cb68);
      R1 = R1 OR R2;
      R2 = DM(0x25cbfc);
      R0 = R0 OR R2;
      R2 = DM(0x25cc8c);
      R1 = R1 OR R2;
      R2 = DM(0x25cd20);
      R0 = R0 OR R2;
      R2 = DM(0x25cdb0);
      R1 = R1 OR R2;
      R2 = DM(0x25ce44);
      R0 = R0 OR R2;
      R12 = 0xffff;
      R0 = R0 AND R12;
      R1 = LSHIFT R1 BY -16;
      R0 = R0 OR R1;
      R1 = DM(0x200e8aa0);
      DM(0x200e8aa0) = R0;
      R0 = R0 OR R1;
      IF NE JUMP 0xbec900;              // voice inserts
      JUMP 0xbea400;                    // no insert
.fast144..end:
      .type fast144.,STT_FUNC;
