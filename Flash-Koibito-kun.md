# Flash Koibito-kun

**Japanese title:** FLASH 恋人クン（ふらっしゅ こいびとくん）

<a href="images/flash-koibito-kun/title-menus/f000818.png"><img src="images/flash-koibito-kun/title-menus/f000818.png" width="224" alt="Flash Koibito-kun screenshot"></a>

**Flash Koibito-kun** (Japanese: FLASH 恋人クン) is a WonderSwan Color game. **Release:** Japan: 28 December 2000. It was developed by Koto Laboratory and published by Kobunsha. It saves to [EEPROM](Glossary#eeprom) on the cartridge (2 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `a3d6717efdb8f243fe86b4c3d869a9734a2e02d3`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/flash-koibito-kun/opening/f000082.png"><img src="images/flash-koibito-kun/opening/f000082.png" width="224" alt="Flash Koibito-kun screenshot"></a> <a href="images/flash-koibito-kun/opening/f001806.png"><img src="images/flash-koibito-kun/opening/f001806.png" width="224" alt="Flash Koibito-kun screenshot"></a> <a href="images/flash-koibito-kun/opening/f002916.png"><img src="images/flash-koibito-kun/opening/f002916.png" width="224" alt="Flash Koibito-kun screenshot"></a> <a href="images/flash-koibito-kun/opening/f003636.png"><img src="images/flash-koibito-kun/opening/f003636.png" width="224" alt="Flash Koibito-kun screenshot"></a> <a href="images/flash-koibito-kun/opening/f006442.png"><img src="images/flash-koibito-kun/opening/f006442.png" width="224" alt="Flash Koibito-kun screenshot"></a> <a href="images/flash-koibito-kun/opening/f007342.png"><img src="images/flash-koibito-kun/opening/f007342.png" width="224" alt="Flash Koibito-kun screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 25 pictures: [screenshot gallery](Flash-Koibito-kun-Screenshots).

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START). Its code checks X1, X2, X3, X4, A, B, START individually; Y1, Y2, Y3, Y4 are read but no individual check for them was found.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. Possible cause of the difference: save-memory contents at power-on. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Save (EEPROM): SDK save library (reads a word from the WonderSwan's built-in EEPROM (monochrome-mode version)); SDK save library (standard build) (unlocks the cartridge save EEPROM for writing (write-enable); reads a word from the save EEPROM in the cartridge; writes a word to the save EEPROM in the cartridge; writes a word to the WonderSwan's built-in EEPROM).
  - Sound: sound data (a set of twelve built-in instrument waveforms).

<details><summary>Library routines found in this ROM (8)</summary>

| Routine | ROM offset |
|---|---|
| ws_eeprom_read_word_internal | 0x1404f8 |
| ws_eeprom_write_word_internal | 0x140525 |
| ws_eeprom_read_word | 0x1405c3 |
| ws_eeprom_write_word | 0x140669 |
| ws_eeprom_write_unlock | 0x140567 |
| sdk_ieep_registry_find | 0x14037c |
| sdk_ieep_registry_pick_slot | 0x14043e |
| sdk_ieep_registry_update_rank | 0x1403a7 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 143 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `011a` (held, 2 bytes), `011c` (just pressed, 2 bytes), `011e` (previous frame, 2 bytes), `0120` (held, 2 bytes), `01e1` (held, 1 byte), `01e2` (held, 1 byte), `01e3` (just pressed, 1 byte), `01e4` (just pressed, 1 byte), `01e5` (previous frame, 1 byte), `01e6` (previous frame, 1 byte), `0234` (just pressed, 1 byte), `0235` (just pressed, 1 byte), `02d2` (held, 2 bytes), `02d4` (just pressed, 2 bytes); bit values (hex): 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 2 MB (16 Mbit), Bandai 2001 mapper; SHA-1 `a3d6717efdb8f243fe86b4c3d869a9734a2e02d3`.
- **Sources** for the release date and developer: [1](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [2](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [3](https://gamefaqs.gamespot.com/wsc/580422-flash-koibito-kun/data).

<details><summary>Text found in the ROM (11 strings: copyright notices 1, staff credits 10)</summary>

| ROM offset | Text |
|---|---|
| 0x70034 | STAFF |
| 0x70055 | KOBUNSHA HITOSHI SHIMURA |
| 0x7008f | KOBUNSHA KOHSUKE MIKI |
| 0x700c9 | PROGRAM (GAME) SATORU IMAI |
| 0x70103 | PROGRAM (EVENT) HIRONAO KAWABATA |
| 0x7013d | GRAPHIC (GAME) JUNPEI SHIBATA |
| 0x70177 | GRAPHIC (EVENT) TAKASHI TSUNODA |
| 0x701b1 | SCRIPT TAKASHI ISOYAMA |
| 0x701eb | MUSIC & SE YOSHIDAYAMA KOBO |
| 0x70225 | COOPERATION MINTJULEP CO.,LTD. |
| 0x7029a | @KOBUNSHA 2001 @KOTO 2001 |

</details>
