# Kiss yori...: Seaside Serenade: save map

Part of [Kiss yori...: Seaside Serenade](Kiss-yori-Seaside-Serenade#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (46 fields, 23 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0000 | 4096 | not save data | Work area the game uses while running (screen and text buffers); rewritten constantly during play and not checked or loaded as a save | - | likely |
| cartridge SRAM | 1000 | 16 | signature | Fixed text 'Kiss yori WS EDT' marking the memory as formatted. Checked at power-on; if it does not match, the save area 1000-1FFF is cleared and set up again (the game shows 'セーブエリアがこわれています 初期化を行います') | ascii | confirmed |
| cartridge SRAM | 1010 | 2 | slot-used bits | One bit per save: bit 0-3 = files 1-4, bit 4 = AUTO file, bit 5 = player profile. A save is only offered for loading when its bit is set (0x31 in the verified save: file 1, AUTO, profile; 0x33 after a second save in file 2) | bitflags u16le | confirmed |
| cartridge SRAM | 1012 | 2 | file 1 checksum | Sum of the 384 little-endian 16-bit words of the file 1 block, kept to 16 bits | u16le | confirmed |
| cartridge SRAM | 1014 | 2 | file 2 checksum | Sum of the 384 little-endian 16-bit words of the file 2 block, kept to 16 bits | u16le | confirmed |
| cartridge SRAM | 1016 | 2 | file 3 checksum | Sum of the 384 little-endian 16-bit words of the file 3 block, kept to 16 bits | u16le | confirmed |
| cartridge SRAM | 1018 | 2 | file 4 checksum | Sum of the 384 little-endian 16-bit words of the file 4 block, kept to 16 bits | u16le | confirmed |
| cartridge SRAM | 101a | 2 | AUTO file checksum | Sum of the 384 little-endian 16-bit words of the AUTO file block, kept to 16 bits | u16le | confirmed |
| cartridge SRAM | 101c | 1 | profile checksum | Byte sum (8-bit) of the 32 bytes 1F20-1F3F | u8 | confirmed |
| cartridge SRAM | 101d | 1 | shared settings checksum | Byte sum (8-bit) of the 36 bytes 1F40-1F63; checked whenever any file is loaded | u8 | confirmed |
| cartridge SRAM | 101e | 2 | last file saved | Number (1-4) of the last file saved by hand; the AUTO save does not change it. Handed back to the game together with the check result | u16le | confirmed |
| cartridge SRAM | 1020 | 768 | file 1 | Saved game in file 1 (layout below, offsets relative to the file start). Files 2-4 follow at 1320, 1620, 1920, each 0x300 bytes | block | confirmed |
| cartridge SRAM | 1320 | 768 | file 2 | Same layout as file 1 | block | confirmed |
| cartridge SRAM | 1620 | 768 | file 3 | Same layout as file 1; empty in the natural saves | block | confirmed |
| cartridge SRAM | 1920 | 768 | file 4 | Same layout as file 1; empty in the natural saves | block | confirmed |
| cartridge SRAM | 1c20 | 768 | AUTO file | Saved automatically at the start of each day (seen on reaching the home menu on 7/22 and again on 7/23 morning). It is also the staging copy: a save into file 1-4 copies this block as it is | block | confirmed |
| cartridge SRAM | +000 | 17 | file: block A (unknown) | 17 bytes of game state; all zero except +010 (=4 in the natural save, same value also kept in the shared settings at 1F40) | bytes | guessed |
| cartridge SRAM | +011 | 16 | file: block B (unknown, probably per-character values) | 16 bytes; mostly 0 or 5 in the natural save. Byte +01A changed 0->5 overnight (7/22 -> 7/23) | bytes | guessed |
| cartridge SRAM | +021 | 1 | file: unknown byte | Single byte of game state | u8 | guessed |
| cartridge SRAM | +022 | 1 | file: unknown byte | Single byte of game state | u8 | guessed |
| cartridge SRAM | +023 | 12 | file: story variables (part 1, unknown) | Start of the 424-byte story-variable area (game memory 052E-06D5) | bytes | guessed |
| cartridge SRAM | +02f | 6 | file: copy of player profile | Copy of the birthday / blood type / hobby bytes kept in the profile block at 1F20-1F25 | bytes | confirmed |
| cartridge SRAM | +035 | 1 | file: time of day (probably) | Shown on the file list next to the date; 0 = morning (朝) in both natural saves | u8 | likely |
| cartridge SRAM | +036 | 1 | file: day number | Day of the summer: 1 = 7/22; the date shown is July (21 + day), rolling into August and September after the 31st | u8 | confirmed |
| cartridge SRAM | +037 | 1 | file: place | Where the player is; picks the place picture and name on the file list (0 = 自室, own room) | u8 | likely |
| cartridge SRAM | +038 | 404 | file: story variables (part 2, unknown) | Rest of the story-variable area; includes a 160-byte run of 0xFF at +054..+0F3 (unset flags or not-yet-met values) | bytes | guessed |
| cartridge SRAM | +1cc | 10 | file: player name | Family name (5 characters) then given name (5 characters); each character is its number in the kana table (あ=0, い=1 ... か=5 ... ひ=26, ら=40, わ=45), 0xFF = empty. Natural save: ひらかわけ けいたきか. Default ひらかわ けいた | kana index | confirmed |
| cartridge SRAM | +1d6 | 18 | file: unknown words | Nine 16-bit values (0x5A, 0x28, 0x34, 0x28, 0, 0, 0x9C51, 0xD404, 0 in the natural save) | u16le x9 | guessed |
| cartridge SRAM | +1e8 | 6 | file: unknown words | Three 16-bit values (zero in the natural save) | u16le x3 | guessed |
| cartridge SRAM | +1ee | 18 | file: unused | Never written by the save code; zero | - | confirmed |
| cartridge SRAM | +200 | 7 | file: unknown bytes | Game state copied from memory 0134-013A | bytes | guessed |
| cartridge SRAM | +207 | 10 | file: unknown words | Game state copied from memory 014A-0153 | bytes | guessed |
| cartridge SRAM | +211 | 1 | file: unknown byte | Memory 0155 | u8 | guessed |
| cartridge SRAM | +212 | 7 | file: unknown bytes | Memory 0157-015D; bit 0 of the last byte decides, when the AUTO file is loaded, where a screen position is restored from | bytes | guessed |
| cartridge SRAM | +219 | 48 | file: screen/scene state | Memory 0300-032F. On loading, bytes +219 and +21B..+220 are skipped (not restored); +21D..+220 hold a position used when the AUTO file is loaded | bytes | guessed |
| cartridge SRAM | +249 | 183 | file: unused | Never written by the save code; zero (still counted in the checksum) | - | confirmed |
| cartridge SRAM | 1f20 | 2 | profile: birthday | Birth month and day (1/1 in the natural save, as entered on the いろいろ教えて screen). On first setup the game takes them from the console owner birthday when valid, else 1/1 | u8 x2 | likely |
| cartridge SRAM | 1f22 | 1 | profile: blood type | 1 = A (shown as A型) | u8 | likely |
| cartridge SRAM | 1f23 | 1 | profile: hobby | 0x0A in the natural save, with 読書 (reading) chosen | u8 | likely |
| cartridge SRAM | 1f24 | 2 | profile: unknown | 0, 1 in the natural save; set when the profile is confirmed | u8 x2 | guessed |
| cartridge SRAM | 1f26 | 10 | profile: player name | Same name as in the files (family 5 + given 5 kana numbers); default ひらかわ けいた written at setup | kana index | confirmed |
| cartridge SRAM | 1f30 | 16 | profile: unused | Zero; counted in the profile checksum | - | confirmed |
| cartridge SRAM | 1f40 | 7 | shared settings: block (unknown) | Memory 042F-0435, saved with every file save; 1F40 = 4 and 1F44 = 0x10 after the first AUTO save. On loading, bit 0 of the first byte and the top 2 bits of the last byte are kept from memory | bytes | guessed |
| cartridge SRAM | 1f47 | 7 | shared settings: options (probably the configuration menu) | Memory 06D7, 06D8-06D9, 06DA, 06E6, 0156, 0154. Defaults 0,1,2,3,0,1,1 written at setup; unchanged by play so far | bytes | guessed |
| cartridge SRAM | 1f4e | 22 | shared settings: unused | Zero; counted in the checksum at 101D | - | confirmed |
| cartridge SRAM | 1f64 | 156 | unused | Never written; zero | - | likely |

## Saved fields (9)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x11000-1100f | 16 | sram_signature | code f000:0466/f000:030b; boot-time reads f000:0480 | f000:0334 |
| 0x11010-11011 | 2 | sram_used_bits | code; diff test saves | f000:0593,f000:05bf,f000:0698,f000:051e,f000:0549 |
| 0x11012-1101b | 10 | sram_file_sums | code; recomputed test saves | f000:066e |
| 0x1101c | 1 | sram_profile_sum | code; recomputed a test save | f000:06e0,f000:0551 |
| 0x1101d | 1 | sram_shared_sum | code; recomputed a test save | f000:0680,f000:06f2 |
| 0x1101e-1101f | 2 | sram_last_file | code; diff test saves | f000:0587 |
| 0x11020-11f1f | 3840 | sram_files | code f000:0571 | f000:05ab,f000:05cb-0646 |
| 0x11f20-11f3f | 32 | sram_profile | code f000:0685,f000:030b | f000:06a4,f000:06ac |
| 0x11f40-11f63 | 36 | sram_shared | code f000:05f8,f000:06ae | f000:0601-0614,f000:06b7-06ca |

## Game code that changes saved values (13)

| Address | Name | Updates |
|---|---|---|
| f000:0466 | check_save(AX=file 0-3, 4 AUTO, 5 profile) -> 0 ok,1 empty,2 bad sum,3 no signature,4 bad profile/shared sum; DX=last file | - |
| f000:0571 | save_file(AX=0-3 copy AUTO block to file; 4 fill AUTO from RAM) | sram_files,  sram_used_bits,  sram_file_sums,  sram_last_file,  sram_shared,  sram_shared_sum |
| f000:0685 | save_profile | sram_profile,  sram_shared,  both byte sums,  used bit 5 |
| f000:030b | format_save_area | signature,  header zeroed,  1020-1fff zeroed,  profile/shared defaults (birthday from console owner data via f000:fa27) |
| f000:0504 | erase_file(AX=0-3/AUTO or 5 profile) | used bits,  sums,  file block |
| f000:06f7 | load_file(AX) | RAM (inverse of save_file; skips 0300, 0302-0307; AUTO restores 0186/0188) |
| f000:07fc | load_profile | RAM 053a,  06db,  shared sources |
| f000:606d script_op_check_format | script op: check profile, format when signature bad (calls 0466(5), 030b) | - |
| f000:607d script_op_file_info | script op: file status into RAM 0400+n, copy file +035..+037 and +1cc name for the file list | RAM 0400.. |
| f000:60f9 script_op_save | script op: save (AX 0-4 -> 0571, 5 -> 0685) | - |
| f000:6112 script_op_load | script op: load (5 -> 07fc, 0x0a -> keep position) | - |
| f000:59c9 | draw_date | screen |
| f000:57b8 | draw_place_picture | screen |
