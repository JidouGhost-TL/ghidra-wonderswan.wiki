# Dicing Knight.: save map

Part of [Dicing Knight.](Dicing-Knight#save-data); all games: [Home](Home), [Save data](Save-Data).

Mapped saved fields, with their CPU addresses or save-memory offsets where recorded, their sizes in bytes, names and meanings. A working address can be in internal RAM or in the cartridge's SRAM window; it is separate from the save-file offset. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).


## Saved fields (1)

This count is the number of mapped field rows, not the number of bytes. Writers are shown as code addresses where known; otherwise a number gives the count of recorded writer routines, with zero meaning none was recorded. EEPROM offsets refer to the named save memory, not CPU addresses. CPU addresses 0x10000–0x1ffff are the cartridge SRAM window, not internal RAM.

| Location | Size | Name | Meaning | Writer routines or count |
|---|---|---|---|---|
| 0x2182-2310 | 399 | sram_e082 | - | 2 |

## Game code that changes saved values (2)

| Address | Name | Updates |
|---|---|---|
| f000:d90b | set_sram_e082_const *(guessed)* | sram_e082 |
| f000:e176 | set_sram_e082_const *(guessed)* | sram_e082 |
