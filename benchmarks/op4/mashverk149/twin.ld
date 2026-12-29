ENTRY(twin_entry)
PHDRS { rx PT_LOAD FLAGS(5); rw PT_LOAD FLAGS(6); }
SECTIONS {
 . = 0x46860000;
 .text : { KEEP(*(.first)) *(.text*) *(.rodata*) *(.data*) . = ALIGN(32); } :rx
 _data_end = .;
 ASSERT(_data_end <= 0x46872dc0, "No room before original scratch buffer")
 .bss (NOLOAD) : {
    . = ABSOLUTE(0x46872dc0);
    *(.playing) *(.bss*) *(COMMON)
    . = ALIGN(32);
    *(.tdm126)
    . = ABSOLUTE(0x4689f000);
    . += 128;
    . = ABSOLUTE(0x468a0000);
    *(.wtmeta)
    . = ALIGN(32);
    *(.wtstate)
    *(.slots129)
    *(.check147)
    . = ABSOLUTE(0x468d3000);
    *(.preview131)
    . = ALIGN(32);
 } :rw
 _end = .;
 ASSERT(_end < 0x468f0000, "runtime overlap")
 /DISCARD/ : { *(.comment) *(.note*) *(.eh_frame*) }
}
