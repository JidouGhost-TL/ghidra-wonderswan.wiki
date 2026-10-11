# Guilty Gear Petit 2

**Japanese title:** GUILTY GEAR PETIT2（ぎるてぃぎあ ぷち つー）

<a href="images/guilty-gear-petit-2/title-menus/f000456.png"><img src="images/guilty-gear-petit-2/title-menus/f000456.png" width="224" alt="Guilty Gear Petit 2 screenshot"></a>

**Guilty Gear Petit 2** (Japanese: GUILTY GEAR PETIT2) is a WonderSwan Color game. **Release:** Japan: 27 September 2001. It was probably developed by Arc System Works and published by Sammy. The cartridge header declares battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `f7aeab6724154f7ef6a389f9f18b7100045e1064`).

**What's documented here:** partial notes on its save data; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Save data](#save-data) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/guilty-gear-petit-2/opening/f000068.png"><img src="images/guilty-gear-petit-2/opening/f000068.png" width="224" alt="Guilty Gear Petit 2 screenshot"></a> <a href="images/guilty-gear-petit-2/opening/f000510.png"><img src="images/guilty-gear-petit-2/opening/f000510.png" width="224" alt="Guilty Gear Petit 2 screenshot"></a> <a href="images/guilty-gear-petit-2/opening/f001374.png"><img src="images/guilty-gear-petit-2/opening/f001374.png" width="224" alt="Guilty Gear Petit 2 screenshot"></a> <a href="images/guilty-gear-petit-2/opening/f001448.png"><img src="images/guilty-gear-petit-2/opening/f001448.png" width="224" alt="Guilty Gear Petit 2 screenshot"></a> <a href="images/guilty-gear-petit-2/opening/f001808.png"><img src="images/guilty-gear-petit-2/opening/f001808.png" width="224" alt="Guilty Gear Petit 2 screenshot"></a> <a href="images/guilty-gear-petit-2/opening/f002662.png"><img src="images/guilty-gear-petit-2/opening/f002662.png" width="224" alt="Guilty Gear Petit 2 screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 53 pictures: [screenshot gallery](Guilty-Gear-Petit-2-Screenshots).

## Save data

**Detailed save map:** [Guilty Gear Petit 2 save map](Guilty-Gear-Petit-2-Save-map): every field, where it sits and what it means.

The game's save code uses battery-backed SRAM on the cartridge.

No checksum over the save blocks was found.

**What the save holds:** 2 fields are mapped; their meanings are not named yet.

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. The emulators took different code paths in this sample. Possible cause of the difference: interrupt timing. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Save (EEPROM): SDK save library (standard build) (unlocks the cartridge save EEPROM for writing (write-enable); reads a word from the save EEPROM in the cartridge; writes a word to the save EEPROM in the cartridge).
  - System: SDK boot code (shows the 'colour-only' warning screen when a WonderSwan Color game is started on a monochrome WonderSwan); graphics for the colour-only warning screen (tile set used by the monochrome fallback); graphics for the colour-only warning screen (the part shared by the older tile sets).

<details><summary>Library routines found in this ROM (7)</summary>

| Routine | ROM offset |
|---|---|
| sdk_display_mono_fallback | 0x341123 |
| ws_eeprom_read_word | 0x35f3cc |
| ws_eeprom_write_word | 0x35f472 |
| ws_eeprom_write_unlock | 0x35f370 |
| sdk_ieep_registry_find | 0x35f16e |
| sdk_ieep_registry_pick_slot | 0x35f230 |
| sdk_ieep_registry_update_rank | 0x35f199 |

</details>

- **Code analysis:** work in progress; 346 functions identified so far. How much of the game's code that covers is not known yet.
- **Button state in RAM:** `0256` (held, 2 bytes), `0258` (other, 2 bytes), `025a` (held, 2 bytes), `025c` (held|other, 1 byte), `025d` (held|other, 1 byte), `0e2a` (held, 2 bytes), `0e2c` (other, 2 bytes), `0eaa` (held, 1 byte), `0eab` (held, 1 byte), `0eac` (changed, 1 byte), `0ead` (changed, 1 byte), `0eae` (held, 1 byte), `0eaf` (held, 1 byte), `0eb0` (changed, 1 byte), `0eb1` (changed, 1 byte), `222b` (held, 1 byte), `222c` (held, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 4 MiB (32 Mbit), Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `f7aeab6724154f7ef6a389f9f18b7100045e1064`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [3](https://de.wikipedia.org/wiki/Liste_der_WonderSwan-Spiele).
