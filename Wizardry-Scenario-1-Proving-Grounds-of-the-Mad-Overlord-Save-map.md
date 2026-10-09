# Wizardry Scenario 1: Proving Grounds of the Mad Overlord: save map

Part of [Wizardry Scenario 1: Proving Grounds of the Mad Overlord](Wizardry-Scenario-1-Proving-Grounds-of-the-Mad-Overlord#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (48 fields, 21 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0x0000 | 0x2fb2 | work area low | Not save data: the game uses this part of the cartridge memory as working space (screen text buffers are drawn at 0x1602 onward). Its contents are not checked or read back at power-on | - | confirmed |
| cartridge SRAM | 0x2fb2 | 0x10 | signature 1 | Fixed text WANDER SWAN WIZ1. Checked at power-on; if missing the memory is wiped and a new default roster is made | ascii | confirmed |
| cartridge SRAM | 0x2fc2 | 0x8ac | roster | Character roster: 20 records of 0x6F (111) bytes, record n at 0x2FC2 + n*0x6F. A new memory holds 6 ready-made characters (せんし1, せんし2, そうりょ1, とうぞく, まほうつかい1, まほうつかい2); records 6-19 stay zero until characters are made. The rows below give the record layout using record 0 (offsets 0x2FC2+x); the game edits these records directly in place, there is no separate save command | struct[20] | confirmed |
| cartridge SRAM | 0x2fc2 | 0xa | rec name | Character name in the game's own character codes, ended by 0xFF; every default name starts with byte 0x02 (likely a letter-set marker). Longest default name uses 9 bytes | text (game codes), 0xFF end | likely |
| cartridge SRAM | 0x2fcc | 0x2 | rec level | Character level (L 1 on the roster list) | u16le | confirmed |
| cartridge SRAM | 0x2fce | 0x2 | rec unknown 0c | Unknown; zero in all states seen | - | guessed |
| cartridge SRAM | 0x2fd0 | 0x2 | rec hp | Current hit points | u16le | confirmed |
| cartridge SRAM | 0x2fd2 | 0x2 | rec hp max | Maximum hit points | u16le | confirmed |
| cartridge SRAM | 0x2fd4 | 0x1 | rec ac base | Armour class before armour (10; for a ninja it is computed from level) | s8 | confirmed |
| cartridge SRAM | 0x2fd5 | 0x2 | rec ac mods | Two armour class adjustments added to the shown A.C. (zero outside battle; likely temporary spell effects) | s8 x2 | likely |
| cartridge SRAM | 0x2fd7 | 0x1 | rec ac | Armour class with worn equipment (shown as A.C.). Recomputed from the base value and the equipped items whenever equipment changes | s8 | confirmed |
| cartridge SRAM | 0x2fd8 | 0x6 | rec stats | Six attributes in screen order: strength, IQ (ちえ), piety (しんこうしん), vitality (せいめいりょく), agility (すばやさ), luck (うんのつよさ) | u8 x6 | confirmed |
| cartridge SRAM | 0x2fde | 0x1 | rec alignment | Alignment: 0 good (G), 1 neutral (N); 2 likely evil | u8 | confirmed |
| cartridge SRAM | 0x2fdf | 0x1 | rec age | Age in years (ねんれい 16) | u8 | likely |
| cartridge SRAM | 0x2fe0 | 0x1 | rec race | Race: 0 human, 4 hobbit seen (likely 1 elf, 2 dwarf, 3 gnome) | u8 | confirmed |
| cartridge SRAM | 0x2fe1 | 0x1 | rec class | Class: 0 fighter, 1 mage, 2 priest, 3 thief seen; code treats 5/6 like fighters and 7 as ninja (likely 4 bishop, 5 samurai, 6 lord, 7 ninja) | u8 | confirmed |
| cartridge SRAM | 0x2fe2 | 0x5 | rec saves | Five saving-throw values (lower is better), from level, luck, class and race | u8 x5 | confirmed |
| cartridge SRAM | 0x2fe7 | 0x2 | rec item props | Special properties collected from the items carried and worn (bits copied from each item's data) | u16le bitflags | likely |
| cartridge SRAM | 0x2fe9 | 0x1 | rec attacks | Number of attacks per round (from class and level; a weapon can raise it) | u8 | likely |
| cartridge SRAM | 0x2fea | 0x1 | rec to hit | To-hit bonus from class, level, strength and the worn weapon | u8 | confirmed |
| cartridge SRAM | 0x2feb | 0x1 | rec regen | Sum of the healing/draining values of the carried items (shown as a mark next to HP when not zero) | s8 | likely |
| cartridge SRAM | 0x2fec | 0x3 | rec damage | Damage of the bare hand or worn weapon: byte 0 = 2 (not resolved), byte 1 = spread (max-min), byte 2 = minimum plus strength bonus | u8 x3 | likely |
| cartridge SRAM | 0x2fef | 0x1 | rec critical | 1 when the character can land critical hits (ninja, or certain items worn); a cursed worn item clears it | u8 | likely |
| cartridge SRAM | 0x2ff0 | 0x1 | rec unknown 2e | Unknown; zero in all states seen | - | guessed |
| cartridge SRAM | 0x2ff1 | 0x1 | rec item count | Number of items carried (0-8) | u8 | confirmed |
| cartridge SRAM | 0x2ff2 | 0xe | rec mage spells | Mage spell data (default for mages: 01 11); exact layout of spell points and known spells not resolved | bytes | guessed |
| cartridge SRAM | 0x3000 | 0xe | rec priest spells | Priest spell data (default for priests: 02 11); exact layout not resolved | bytes | guessed |
| cartridge SRAM | 0x300e | 0x10 | rec items | Up to 8 items, 2 bytes each: item number, then flags. Flag 0x02 = worn/equipped (only these count for A.C. and weapon, and only these are listed with * on the status page); 0x04 = cursed (likely); 0x01 always set (meaning not resolved) | (u8 item, u8 flags) x8 | confirmed |
| cartridge SRAM | 0x301e | 0x2 | rec status | Condition flags. 0 = OK (せいじょう). Bits 0x40, 0x80, 0x100 pick the status word on the roster and grey the name (likely dead / ashes / lost); any of 0x1FC replaces max HP with a status word; 0x0001 or 0x8000 keep the character out of the tavern party list (likely 0x0001 = away in the maze) | u16le bitflags | likely |
| cartridge SRAM | 0x3020 | 0xc | rec unknown 5e | Unknown; zero in all states seen (gold and experience, both 0 on screen, are probably stored here or at +0x06/+0x0C) | - | guessed |
| cartridge SRAM | 0x302c | 0x1 | rec unknown 6a | Unknown counter; became 3 for せんし1 after he rested in the inn stables (うまごや). Possibly a week/day counter toward age | u8 | guessed |
| cartridge SRAM | 0x302d | 0x4 | rec unknown 6b | Unknown; zero in all states seen | - | guessed |
| cartridge SRAM | 0x386e | 0x2 | options | Game option word; loaded into working memory at power-on. Bit 0 switches how race names are written | u16le bitflags | likely |
| cartridge SRAM | 0x3870 | 0x7b | shop stock | Shop stock, one byte per item number (byte at 0x3870+item): 0xFF = unlimited, else count left (likely Boltac's shop) | u8[123] | likely |
| cartridge SRAM | 0x38eb | 0x2f1 | unknown 38eb | Unknown; zero in all states seen | - | guessed |
| cartridge SRAM | 0x3bdc | 0x1 | roster count | Number of characters in the roster (6 on a new memory) | u8 | confirmed |
| cartridge SRAM | 0x3bdd | 0x1 | setting 3bdd | A game setting loaded at power-on (9 on a new memory); meaning not resolved | u8 | likely |
| cartridge SRAM | 0x3bde | 0x516 | unknown 3bde | Unknown; zero in all states seen | - | guessed |
| cartridge SRAM | 0x40f4 | 0xa | list 40f4 | Ten bytes set to 0x0A..0x13 on a new memory; meaning not resolved | u8[10] | guessed |
| cartridge SRAM | 0x40fe | 0x12 | unknown 40fe | Unknown; zero | - | guessed |
| cartridge SRAM | 0x4110 | 0x6 | text 4110 | Text WIZ-S with a zero end, set on a new memory; meaning not resolved | ascii | guessed |
| cartridge SRAM | 0x4116 | 0x3c | unknown 4116 | Unknown; zero | - | guessed |
| cartridge SRAM | 0x4152 | 0x4 | checksum | Check value: 32-bit sum of all bytes 0x2FC2-0x4151. Rewritten after every change to the roster or settings; checked at power-on | u32le sum | confirmed |
| cartridge SRAM | 0x4156 | 0x1cc | work area mid | Not save data (not checked; working space) | - | likely |
| cartridge SRAM | 0x4322 | 0x1194 | backup | Backup copy of 0x2FC2-0x4155 (records, settings and check value). Made when START is chosen on the title screen; if the main copy fails its check but both signatures are good, the backup is copied back | copy | confirmed |
| cartridge SRAM | 0x54b6 | 0x2b3a | work area high | Not save data (working space) | - | likely |
| cartridge SRAM | 0x7ff0 | 0x10 | signature 2 | Fixed text 2000BANDAI/STING, checked at power-on | ascii | confirmed |
| built-in EEPROM | 0x0000 | 0x800 | not used | The game does not keep its save in the console's internal memory; identical in boot and a test save | - | confirmed |

## Saved fields (12)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x12fb2-12fc1 | 16 | sram_sig_wiz1 | code 2000:4a60 compare / format write; boot-time reads a test save | 2000:4a60 (format) |
| 0x12fc2-1386d | 0x8ac | sram_roster | code 2000:4b74 defaults, 7000:2f6c..332d derived fields; diff test saves | 2000:4b74, 7000:2f6c, 7000:2fbb, 7000:30b1, 7000:3182, 7000:3210, 7000:332d, bank F3 castle routines (unresolved) |
| 0x12fd7 | 1 | sram_rec0_ac | code 7000:30b1; diff test saves; verify a test save | 7000:30b1 |
| 0x1386e | 2 | sram_options | code 2000:4a60 | 2000:4a60 (format=0), options menu (unresolved) |
| 0x13870-138ea | 0x7b | sram_shop_stock | code 2000:4c90 from ROM 2000:4cbc | 2000:4c90 |
| 0x13bdc | 1 | sram_roster_count | code 2000:4b74, 2000:20b98 | 2000:4b74 |
| 0x13bdd | 1 | sram_setting_3bdd | code 2000:4a60 | 2000:4a60 |
| 0x140f4-140fd | 10 | sram_list_40f4 | code 2000:4a60 | 2000:4a60 |
| 0x14110-14115 | 6 | sram_text_wiz_s | code 2000:4cf7 | 2000:4cf7 |
| 0x14152-14155 | 4 | sram_checksum | code 2000:4d18/4d3f; recomputed test saves | 2000:4d3f |
| 0x14322-154b5 | 0x1194 | sram_backup | code 2000:4d57/4d80; a test save identical to main | 2000:4d57 |
| 0x17ff0-17fff | 16 | sram_sig_bandai | code 2000:4a60; boot-time reads a test save | 2000:4a60 |

## Game code that changes saved values (17)

| Address | Name | Updates |
|---|---|---|
| 2000:4a60 | boot_check_or_format | ram 0178,  ram 08ca; on fail: whole SRAM,  signatures,  386e,  3bdd,  40f4 |
| 2000:4b74 | make_default_roster | sram_roster records 0-5,  sram_roster_count |
| 2000:4c90 | init_shop_stock | sram_shop_stock |
| 2000:4cf7 | init_text_wiz_s | sram 4110 |
| 2000:4d18 | sum_save | returns dx:ax |
| 2000:4d3f | store_save_sum | sram_checksum |
| 2000:4d57 | backup_save | sram_backup |
| 2000:4d80 | restore_backup | sram_roster..sram_checksum |
| 7000:2f6c | recompute_character | record +0x25..+0x2d,  +0x12..+0x15,  +0x20..+0x24,  +0x27,  +0x28 |
| 7000:2fbb | compute_saving_throws | record +0x20..+0x24 |
| 7000:30b1 | compute_armour_class | record +0x12,  +0x15 (+0x2b ninja) |
| 7000:3182 | compute_to_hit | record +0x28,  +0x2c |
| 7000:3210 | apply_weapon | record +0x27,  +0x28,  +0x2b,  +0x2c,  +0x25,  +0x2d |
| 7000:332d | sum_item_regen | record +0x29 |
| 2000:25b3a | draw_party_panel | screen buffer sram 1602 |
| 2000:25f0e | draw_roster_line | screen buffer sram 1602 |
| 2000:20b98 | list_free_characters | ram 08b5..,  08c9 |
