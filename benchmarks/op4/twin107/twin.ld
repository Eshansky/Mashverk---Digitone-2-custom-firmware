ENTRY(twin_entry)
PHDRS { rx PT_LOAD FLAGS(5); rw PT_LOAD FLAGS(6); }
SECTIONS {
 . = 0x46860000;
 .text : { KEEP(*(.first)) *(.text*) *(.rodata*) *(.data*) . = ALIGN(32); } :rx
 _data_end = .;
 .bss (NOLOAD) : { *(.bss*) *(COMMON) . = ALIGN(32); } :rw
 _end = .;
 ASSERT(_end < 0x468f0000, "runtime overlap")
 /DISCARD/ : { *(.comment) *(.note*) *(.eh_frame*) }
}
