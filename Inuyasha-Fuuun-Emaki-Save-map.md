# Inuyasha: Fuuun Emaki: save map

Part of [Inuyasha: Fuuun Emaki](Inuyasha-Fuuun-Emaki#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (30 fields, 10 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0000 | 20480 (0x5000) | working memory (low) | Game working memory kept in the battery RAM (screen, battle and script state). Not part of the save: at power-on nothing here is read before the game rewrites it. | mixed | confirmed |
| cartridge SRAM | 5000 | 2 | save type flags | Bit 0x10 = a story save exists (Continue resumes on the chapter map). Bit 0x20 = second save type, written by a different save command that also resets the area number to 0x30 (probably a save after finishing the story). Either bit adds the third title menu item (Hundred-opponent mode) and the Continue choice. Other bits are always 0. | u16le bitflags (only 0x30 kept) | confirmed (bit 0x10); likely (bit 0x20 meaning) |
| cartridge SRAM | 5002 | 4 | obtained-entry flags | 32 flag bits. Bits 0-19 mark which of the 20 collectible entries (items/techniques that can be equipped) have been obtained; a story command sets bit N, other code tests bit N. Bits 0x0001, 0x0008 and 0x8000 of the upper word are tested as separate story switches. New game starts with 0x0000000F \| 0x00010000. | u32le bitflags (two u16le words) | likely |
| cartridge SRAM | 5006 | 40 (20 x 2) | entry counters | One counter per collectible entry (20 entries, index 0-19). Raised by 1 (up to 0x1000) when that entry is used/earned, and shown as the entry level for equipped slots. Natural save: entry 16 = 1, all others 0. | u16le array [20] | likely |
| cartridge SRAM | 502e | 2 | return screen | Screen/mode number to return to; the save stores the remembered mode and loading puts it back as the current mode. Low byte used, high byte 0. Natural save: 0. | u16le (u8 used) | likely |
| cartridge SRAM | 5030 | 2 | map layout | Number of the chapter map layout; picks the ROM table that lists the map points. Set by a story command. Natural save (chapter 1, mountain): 0x1b. | u16le | likely |
| cartridge SRAM | 5032 | 2 | event number | Number set by a story command together with a pending-event flag; meaning not pinned down. Natural save: 0x0a. | u16le | guessed |
| cartridge SRAM | 5034 | 2 | area number | Current area/scene number used by the story script to branch; areas 0x30/0x36/0x39/0x3c/0x3d/0x4c place the party at map point 0. New game value 0x30. Natural save: 0x30. | u16le | likely |
| cartridge SRAM | 5036 | 2 | map location | Index (0-39) of the map point where the party stands on the chapter map; loading puts it into both the cursor and the current-location variables. Natural save: 0x11 (point 17). | u16le | confirmed |
| cartridge SRAM | 5038 | 2 | console-memory byte | First byte of 10 bytes the game reads from the console's built-in memory at new game (same read also decides an extra unlock bit for the first character). Saved and loaded but NOT covered by the check value. Natural save: 0. | u16le (u8 used) | guessed |
| cartridge SRAM | 503a | 2 | check value | 16-bit sum of the saved words (see notes: flags word masked to 0x30; skips 0x5038 and the per-point word +8) plus 0x17EF. On mismatch at load the game resets to new-game values and rewrites the save. | u16le sum16+0x17EF | confirmed |
| cartridge SRAM | 503c | 196 (0xc4) | unused | Never written by the save routine; zero. | - | confirmed |
| cartridge SRAM | 5100 | 4 | char record +00 (x5) | Not saved (always 0 in the save). Repeats for 5 character records at 0x5100 + 0x24*k. | - | confirmed |
| cartridge SRAM | 5104 | 2 | char +04 (x5) | Per-character value, 1 at new game and in the natural save; meaning unknown (possibly a level). | u16le | guessed |
| cartridge SRAM | 5106 | 8 | char record +06  +0D (x5) | Not saved (always 0 in the save). | - | confirmed |
| cartridge SRAM | 510e | 2 | char +0E (x5) | Per-character value, 0x32 (50) at new game and in the natural save; meaning unknown. | u16le | guessed |
| cartridge SRAM | 5110 | 2 | char +10 (x5) | Per-character value, 0 so far; meaning unknown. | u16le | guessed |
| cartridge SRAM | 5112 | 8 (4 x 2) | char equipped slots (x5) | Four equip slots per character: index (0-19) of the collectible entry placed in the slot, 0xFFFF = empty. Natural save: all empty. | u16le [4] | likely |
| cartridge SRAM | 511a | 2 | char technique flags (x5) | Bit flags of the moves this character has unlocked; story commands OR bits in, each character has a fixed mask (first 0x1FF, second 0x1F, third 0x03, fourth 0x07). New game: 0x1F, 0x10, 0x01, 0x06, 0x07 (+0x100 on the first character if the console-memory check passes). Natural save: same as new game. | u16le bitflags | likely |
| cartridge SRAM | 511c | 8 (4 x 2) | char stat bonuses (x5) | Four bonus values added to the character's fighting stats when a fight starts (+1C capped at 100, +1E, +20, +22). 0 so far. | u16le [4] | likely |
| cartridge SRAM | 51b4 | 204 (0xcc) | unused | Not written by the save routine; zero. | - | confirmed |
| cartridge SRAM | 5280 | 2 | map point flags (x40) | Flags of one chapter-map point; 40 records of 12 bytes at 0x5280 + 0x0C*k. Bit 0x01 = point is present/selectable, 0x10 = its event value reached 0 (done), 0x40 = point created with no event value, 0x20 also seen (meaning unknown). Natural save: 5 points present (k=0,8,14,17,27). | u16le bitflags | likely |
| cartridge SRAM | 5282 | 2 | map point X (x40) | Horizontal position of the point on the map, in 1/16 pixel (ROM tile value x 128). | u16le | likely |
| cartridge SRAM | 5284 | 2 | map point Y (x40) | Vertical position of the point, same units. | u16le | likely |
| cartridge SRAM | 5286 | 2 | map point event (x40) | Scene/event number started when the party chooses this point; a story command can change it; 0 marks the point done. | u16le | likely |
| cartridge SRAM | 5288 | 2 | map point +08 (x40) | Not saved: live sprite handle. The save skips it and the load routine writes 0xFFFF here (into the save area itself). Not covered by the check value. | u16le (always 0xFFFF) | confirmed |
| cartridge SRAM | 528a | 2 | map point id (x40) | Point id (key into the ROM point table). Natural save ids: 0 (k=0), 0x16, 0x19, 0x04, 0x03. | u16le | likely |
| cartridge SRAM | 5460 | 2976 (0xba0) | working memory (mid) | Working memory (battle/menu state). Not read at power-on before being rewritten; not part of the save. | mixed | confirmed |
| cartridge SRAM | 6000 | 8192 (0x2000) | working memory (high, includes live copies) | Live game variables. 0x6000-0x60B3 hold the live character records, 0x6800-0x6866 the live progress values and 0x6870-0x6A4F the live map points that the save block copies; the rest is screen/battle state. Rewritten from the save block (or new-game values) when a game is started, so not part of the save itself (only a frame counter at 0x6810 is read before being written). | mixed | confirmed |
| built-in EEPROM | 0000 | 2048 | console memory | Not written by this game in any state (identical to the console default in every state). The game only reads a 10-byte block from it at new game. | - | likely |

## Saved fields (110)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10000-103ef | 1008 | sram_0000 | - | 2 |
| 0x10800-1086f | 112 | sram_0800 | - | 1 |
| 0x10c00-10c01 | 2 | sram_0c00 | - | 2 |
| 0x10c02-10c03 | 2 | sram_0c02 | - | 2 |
| 0x15000-15001 | 2 | save_flags | code 4000:835b write, 4000:8503 load; diff test saves; recomputed check | 4000:834d |
| 0x15002-15003 | 2 | save_entry_flags_lo | code 4000:838d/853a | 4000:834d |
| 0x15004-15005 | 2 | save_entry_flags_hi | code 4000:8395/8542 | 4000:834d |
| 0x15006-15007 | 2 | sram_5006 | inside save block 0x5000-0x545f (code 4000:834d/84f8); see a data file | 1 |
| 0x15008-15009 | 2 | sram_5008 | inside save block 0x5000-0x545f (code 4000:834d/84f8); see a data file | 1 |
| 0x1500a-1500b | 2 | sram_500a | inside save block 0x5000-0x545f (code 4000:834d/84f8); see a data file | 1 |
| 0x1500c-1500d | 2 | sram_500c | inside save block 0x5000-0x545f (code 4000:834d/84f8); see a data file | 1 |
| 0x1500e-1500f | 2 | sram_500e | inside save block 0x5000-0x545f (code 4000:834d/84f8); see a data file | 0 |
| 0x15010-1502d | 30 | sram_5010 | inside save block 0x5000-0x545f (code 4000:834d/84f8); see a data file | 0 |
| 0x1502e-1502f | 2 | save_return_mode | code 4000:8365/850f | 4000:834d |
| 0x15030-15031 | 2 | save_map_layout | code 4000:836d/8517; diff test saves | 4000:834d |
| 0x15032-15033 | 2 | save_event_no | code 4000:8375/851f; diff test saves | 4000:834d |
| 0x15034-15035 | 2 | save_area_no | code 4000:837d/8527 | 4000:834d |
| 0x15036-15037 | 2 | save_map_location | code 4000:8385/852f; diff test saves | 4000:834d |
| 0x15038-1503b | 4 | sram_5038 | inside save block 0x5000-0x545f (code 4000:834d/84f8); see a data file | 0 |
| 0x15104-15105 | 2 | save_char_p04 | code 4000:844c/85f9 | 4000:834d |
| 0x1510e-15123 | 22 | sram_510e | inside save block 0x5000-0x545f (code 4000:834d/84f8); see a data file | 0 |
| 0x15128-15129 | 2 | sram_5128 | inside save block 0x5000-0x545f (code 4000:834d/84f8); see a data file | 0 |
| 0x15132-15147 | 22 | sram_5132 | inside save block 0x5000-0x545f (code 4000:834d/84f8); see a data file | 0 |
| 0x1514c-1514d | 2 | sram_514c | inside save block 0x5000-0x545f (code 4000:834d/84f8); see a data file | 0 |
| 0x15156-1516b | 22 | sram_5156 | inside save block 0x5000-0x545f (code 4000:834d/84f8); see a data file | 0 |
| 0x15170-15171 | 2 | sram_5170 | inside save block 0x5000-0x545f (code 4000:834d/84f8); see a data file | 0 |
| 0x1517a-1518f | 22 | sram_517a | inside save block 0x5000-0x545f (code 4000:834d/84f8); see a data file | 0 |
| 0x15194-15195 | 2 | sram_5194 | inside save block 0x5000-0x545f (code 4000:834d/84f8); see a data file | 0 |
| 0x1519e-151b3 | 22 | sram_519e | inside save block 0x5000-0x545f (code 4000:834d/84f8); see a data file | 0 |
| 0x15280-1545f | 480 | save_map_points | code 4000:84bb-84e4 / 8668-8691; diff test saves | 4000:834d |
| 0x15980-15981 | 2 | sram_5980 | - | 5 |
| 0x15982-15983 | 2 | sram_5982 | - | 1 |
| 0x15984-15985 | 2 | sram_5984 | - | 1 |
| 0x15986 | 1 | sram_5986 | - | 1 |
| 0x15987 | 1 | sram_5987 | - | 1 |
| 0x15988 | 1 | sram_5988 | - | 1 |
| 0x15989 | 1 | sram_5989 | - | 1 |
| 0x16002-16003 | 2 | sram_6002 | - | 1 |
| 0x16004-16005 | 2 | sram_6004 | - | 2 |
| 0x16006-16007 | 2 | sram_6006 | - | 1 |
| 0x16008-16009 | 2 | sram_6008 | - | 1 |
| 0x1600a-1600b | 2 | sram_600a | - | 1 |
| 0x1600c-1600d | 2 | sram_600c | - | 1 |
| 0x1600e-1600f | 2 | sram_600e | - | 2 |
| 0x16010-16011 | 2 | sram_6010 | - | 2 |
| 0x16012-16013 | 2 | sram_6012 | - | 4 |
| 0x16014-16015 | 2 | sram_6014 | - | 4 |
| 0x16016-16017 | 2 | sram_6016 | - | 4 |
| 0x16018-16019 | 2 | sram_6018 | - | 4 |
| 0x1601c-1601d | 2 | sram_601c | - | 2 |
| 0x1601e-1601f | 2 | sram_601e | - | 2 |
| 0x16020-16021 | 2 | sram_6020 | - | 2 |
| 0x16022-16023 | 2 | sram_6022 | - | 2 |
| 0x16024-1603d | 26 | sram_6024 | - | 7 |
| 0x1603e-1603f | 2 | sram_603e | - | 3 |
| 0x16040-16061 | 34 | sram_6040 | - | 11 |
| 0x16062-16063 | 2 | sram_6062 | - | 3 |
| 0x16064-16085 | 34 | sram_6064 | - | 11 |
| 0x16086-16087 | 2 | sram_6086 | - | 3 |
| 0x16088-160a9 | 34 | sram_6088 | - | 11 |
| 0x160aa-160ab | 2 | sram_60aa | - | 3 |
| 0x160ac-160b3 | 8 | sram_60ac | - | 4 |
| 0x160b4-160b5 | 2 | sram_60b4 | - | 3 |
| 0x160b8 | 1 | sram_60b8 | - | 11 |
| 0x160c4-160c5 | 2 | sram_60c4 | - | 3 |
| 0x160d7 | 1 | sram_60d7 | - | 3 |
| 0x16806-16807 | 2 | sram_6806 | - | 2 |
| 0x16814-16815 | 2 | sram_6814 | - | 0 |
| 0x16816-16817 | 2 | sram_6816 | - | 10 |
| 0x1681c-1681d | 2 | sram_681c | - | 5 |
| 0x1681e-1681f | 2 | sram_681e | - | 3 |
| 0x16820-16821 | 2 | sram_6820 | - | 3 |
| 0x16822-16823 | 2 | sram_6822 | - | 3 |
| 0x16824-16825 | 2 | sram_6824 | - | 4 |
| 0x16826-16827 | 2 | sram_6826 | - | 3 |
| 0x1682e-1682f | 2 | sram_682e | - | 2 |
| 0x16830-16831 | 2 | sram_6830 | - | 2 |
| 0x16832-16833 | 2 | sram_6832 | - | 2 |
| 0x16834-16835 | 2 | sram_6834 | - | 2 |
| 0x16836-16837 | 2 | sram_6836 | - | 2 |
| 0x16838-16839 | 2 | sram_6838 | - | 2 |
| 0x1683a-1683b | 2 | sram_683a | - | 2 |
| 0x1683c-1683d | 2 | sram_683c | - | 2 |
| 0x1683e-1683f | 2 | sram_683e | - | 2 |
| 0x16840-16841 | 2 | sram_6840 | - | 2 |
| 0x16842-16843 | 2 | sram_6842 | - | 2 |
| 0x16844-16845 | 2 | sram_6844 | - | 2 |
| 0x16846-16847 | 2 | sram_6846 | - | 2 |
| 0x16848-16849 | 2 | sram_6848 | - | 2 |
| 0x1684a-1684b | 2 | sram_684a | - | 2 |
| 0x1684c-1684d | 2 | sram_684c | - | 2 |
| 0x1684e-1684f | 2 | sram_684e | - | 2 |
| 0x16850-16851 | 2 | sram_6850 | - | 2 |
| 0x16852-16853 | 2 | sram_6852 | - | 2 |
| 0x16854 | 1 | sram_6854 | - | 1 |
| 0x16855-1685d | 9 | sram_6855 | - | 0 |
| 0x1685e-1685f | 2 | sram_685e | - | 3 |
| 0x16860-16861 | 2 | sram_6860 | - | 0 |
| 0x16862-16863 | 2 | sram_6862 | - | 1 |
| 0x16864-16865 | 2 | sram_6864 | - | 3 |
| 0x16872-16873 | 2 | sram_6872 | - | 3 |
| 0x16874-16875 | 2 | sram_6874 | - | 3 |
| 0x16876-16877 | 2 | sram_6876 | - | 4 |
| 0x16878-16879 | 2 | sram_6878 | - | 2 |
| 0x1687a-1687b | 2 | sram_687a | - | 3 |
| 0x1687c-16a4f | 468 | sram_687c | - | 5 |
| 0x17f2e | 1 | sram_7f2e | - | 2 |
| 0x17f2f | 1 | sram_7f2f | - | 1 |
| 0x17f30 | 1 | sram_7f30 | - | 1 |
| 0x17f31 | 1 | sram_7f31 | - | 1 |

## Game code that changes saved values (56)

| Address | Name | Updates |
|---|---|---|
| 4000:0ae1 | copy_into_v6816 *(guessed)* | - |
| 4000:0c1a | writes_17_vars_sram_6836_work_etc *(guessed)* | -, sram_6836_work, sram_6838_work, sram_683a_work, sram_683c_work, sram_683e_work, sram_6840_work, sram_6842_work, sram_6844_work, sram_6846_work, sram_6848_work, sram_684a_work, sram_684c_work, sram_684e_work, sra |
| 4000:0fea | set_sram_0c00_const *(guessed)* | sram_0c00 |
| 4000:106a | add_to_sram_0000_etc *(guessed)* | -, sram_0000, sram_0800, sram_0c00, sram_0c02 |
| 4000:1b3d | set_sram_60b4_const *(guessed)* | sram_60b4 |
| 4000:1d9c | set_sram_60c4_const *(guessed)* | sram_60c4 |
| 4000:2301 | set_sram_7f2e_const *(guessed)* | sram_7f2e |
| 4000:25a9 | write_sram_60b6_etc *(guessed)* | sram_60b6, sram_60b8 |
| 4000:269f | script_set_map_layout | 0x6802; rebuilds map points |
| 4000:26bc | script_set_event_no | 0x6804,  0x6800 bit 2 |
| 4000:26d4 | clear_bits_sram_6870 *(guessed)* | sram_6870 |
| 4000:26f8 | write_sram_60b8 *(guessed)* | sram_60b8 |
| 4000:2787 | set_sram_6812_const *(guessed)* | sram_6812 |
| 4000:2798 | set_bits_sram_60b4 *(guessed)* | sram_60b4 |
| 4000:2910 | script_or_char_tech_flags | char record +0x1A |
| 4000:2980 | set_sram_601a_const *(guessed)* | sram_601a |
| 4000:29e9 | writes_6_vars_sram_60b6_etc *(guessed)* | sram_60b6, sram_60b7, sram_60b8, sram_6802, sram_6804, sram_6812 |
| 4000:2c9d | set_bits_sram_6870_etc *(guessed)* | sram_6870, sram_6876 |
| 4000:3624 | set_bits_sram_60b4_etc *(guessed)* | sram_60b4, sram_60b6, sram_60b8 |
| 4000:36b7 | set_sram_60b6_etc_const *(guessed)* | sram_60b6, sram_60b8 |
| 4000:3953 | set_sram_60b6_etc_const *(guessed)* | sram_60b6, sram_60b8 |
| 4000:3a6e | script_set_area_no | 0x6812 |
| 4000:3a80 | script_set_entry_flag | 0x6828+ bit N |
| 4000:3ca8 | add_sub_sram_60d7 *(guessed)* | sram_60d7 |
| 4000:3d23 | set_sram_60c4_const *(guessed)* | sram_60c4 |
| 4000:3e70 | add_to_sram_601a_etc *(guessed)* | sram_601a, sram_60b6, sram_60b8, sram_60c4 |
| 4000:3fd0 | set_sram_60d7_const *(guessed)* | sram_60d7 |
| 4000:463e | write_sram_0000 *(guessed)* | sram_0000 |
| 4000:5135 | mask_char_tech_flags | char record +0x1A (per-character mask) |
| 4000:5353 | write_sram_6012_etc *(guessed)* | sram_6012, sram_6014, sram_6016, sram_6018 |
| 4000:6860 | map_points_clear | 0x6870 points (unless story save flag 0x10 set) |
| 4000:6935 | map_points_build | 0x6870 points,  0x6808/0x680a |
| 4000:69b7 | add_sub_sram_6816_etc *(guessed)* | -, sram_6816, sram_6824 |
| 4000:6a54 | writes_15_vars_sram_601a_etc *(guessed)* | sram_601a, sram_603e, sram_6062, sram_6086, sram_60aa, sram_60b6, sram_6800, sram_6802, sram_6804, sram_6806, sram_6808, sram_680a, sram_6812, sram_6828, sram_682a |
| 4000:6ab3 | writes_6_vars_sram_681c_etc *(guessed)* | sram_681c, sram_681e, sram_6820, sram_6822, sram_6824, sram_6826 |
| 4000:6b24 | add_to_sram_6816_etc *(guessed)* | sram_6816, sram_681c |
| 4000:6c1b | add_to_sram_6816_etc *(guessed)* | sram_6816, sram_681c |
| 4000:76d6 | set_sram_681e_const *(guessed)* | sram_681e |
| 4000:777e | set_sram_681c_etc_const *(guessed)* | sram_681c, sram_6820, sram_6822, sram_6824, sram_6826 |
| 4000:790d | copy_into_sram_5980 *(guessed)* | sram_5980 |
| 4000:7974 | add_sub_sram_6864 *(guessed)* | -, sram_6864 |
| 4000:7a33 | add_sub_sram_6816_etc *(guessed)* | -, sram_6816, sram_685e, sram_6864 |
| 4000:7b64 | writes_8_vars_sram_5986_etc *(guessed)* | sram_5986, sram_5987, sram_5988, sram_5989, sram_7f2e, sram_7f2f, sram_7f30, sram_7f31 |
| 4000:805e | writes_13_vars_sram_5980_etc *(guessed)* | sram_5980, sram_5982, sram_5984, sram_6800, sram_681c, sram_681e, sram_6820, sram_6822, sram_6824, sram_6826, sram_685e, sram_6862, sram_6864 |
| 4000:81c1 | new_game_defaults | live progress,  character records,  map points (new-game values); reads 10 console-memory bytes |
| 4000:834d | save_write | save block 0x5000-0x503b,  0x5100-0x51b3 (5 char records),  0x5280-0x545f (40 map points),  check 0x503a |
| 4000:84f8 | save_load_and_check | live 0x6800 (OR flags),  0x60b6,  0x6802-0x6812,  0x6828-0x6852,  0x6866,  0x6000 records,  0x6870 points; writes 0xFFFF into save +8 of each map point; returns 1 and resets+rewrites on bad check |
| 4000:30c5 | script_save_story | 0x6800 \|= 0x10,  calls save_write,  clears bits |
| 4000:30ee | script_save_type2 | 0x6800 \|= 0x20,  0x6812 = 0x30,  calls save_write |
| 4000:3a37 | script_save_noprompt | calls save_write |
| 4000:2efc | save_yes_no_prompt | returns yes/no |
| 4000:713c | entry_counter_inc | 0x682c+2n (+1,  cap 0x1000) |
| 4000:747f | map_cursor_move | 0x6808 (d-pad,  skips inactive points,  wraps 0..39); chosen point event -> 0x60b8 |
| 4000:68de | map_point_create | one 0x6870 point (flags,  x,  y,  event,  id) |
| 4000:261d | script_set_point_event | map point +6 and done flag 0x10 |
| 4000:8a40 | console_memory_call | dispatcher; function 0xA reads a block from console built-in memory (port 0xBC) |
