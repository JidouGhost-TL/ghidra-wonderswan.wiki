# O-chan no Oekaki Logic

**Japanese title:** おーちゃんのお絵かきロジック（おーちゃんのおえかきろじっく）

<a href="images/o-chan-no-oekaki-logic/title-menus/f000618.png"><img src="images/o-chan-no-oekaki-logic/title-menus/f000618.png" width="224" alt="O-chan no Oekaki Logic screenshot"></a>

**O-chan no Oekaki Logic** (Japanese: おーちゃんのお絵かきロジック) is a WonderSwan game. **Release:** Japan: 6 January 2000. It was probably developed and published by Sunsoft. It saves to [EEPROM](Glossary#eeprom) on the cartridge (2 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `0f73d3112b1184f74e728cf1252ffbee6a146fa6`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/o-chan-no-oekaki-logic/opening/f000122.png"><img src="images/o-chan-no-oekaki-logic/opening/f000122.png" width="224" alt="O-chan no Oekaki Logic screenshot"></a> <a href="images/o-chan-no-oekaki-logic/opening/f000434.png"><img src="images/o-chan-no-oekaki-logic/opening/f000434.png" width="224" alt="O-chan no Oekaki Logic screenshot"></a> <a href="images/o-chan-no-oekaki-logic/title-menus/f000302.png"><img src="images/o-chan-no-oekaki-logic/title-menus/f000302.png" width="224" alt="O-chan no Oekaki Logic screenshot"></a> <a href="images/o-chan-no-oekaki-logic/title-menus/f000618.png"><img src="images/o-chan-no-oekaki-logic/title-menus/f000618.png" width="224" alt="O-chan no Oekaki Logic screenshot"></a> <a href="images/o-chan-no-oekaki-logic/title-menus/f000982.png"><img src="images/o-chan-no-oekaki-logic/title-menus/f000982.png" width="224" alt="O-chan no Oekaki Logic screenshot"></a> <a href="images/o-chan-no-oekaki-logic/title-menus/f001540.png"><img src="images/o-chan-no-oekaki-logic/title-menus/f001540.png" width="224" alt="O-chan no Oekaki Logic screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 11 pictures: [screenshot gallery](O-chan-no-Oekaki-Logic-Screenshots).

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START). Its code checks X1, X2, X3, X4, Y2, Y3, Y4, A, B, START individually; Y1 are read but no individual check for them was found.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Save (EEPROM): SDK save library (reads a word from the WonderSwan's built-in EEPROM (monochrome-mode version)); SDK save library (standard build) (unlocks the cartridge save EEPROM for writing (write-enable); reads a word from the save EEPROM in the cartridge; writes a word to the save EEPROM in the cartridge; writes a word to the WonderSwan's built-in EEPROM).

<details><summary>Library routines found in this ROM (5)</summary>

| Routine | ROM offset |
|---|---|
| ws_eeprom_read_word_internal | 0x003ece |
| ws_eeprom_write_word_internal | 0x003efb |
| ws_eeprom_write_unlock | 0x003f3d |
| ws_eeprom_read_word | 0x003f9a |
| ws_eeprom_write_word | 0x004040 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 96 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `00d8` (held, 2 bytes), `00da` (just pressed, 2 bytes); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 512 KB (4 Mbit), Bandai 2001 mapper; SHA-1 `0f73d3112b1184f74e728cf1252ffbee6a146fa6`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games) [3](https://en.wikipedia.org/wiki/O-Chan_no_Oekaki_Logic).

<details><summary>Text found in the ROM (9 strings: staff credits 9)</summary>

| ROM offset | Text |
|---|---|
| 0x209f | きかく |
| 0x210f | でぃれくたー |
| 0x2155 | おかさか　みちお |
| 0x22dd | たけうち　あきと |
| 0x234d | よしだ　きはる |
| 0x2377 | さうんどせいさく |
| 0x24ff | かいはつ |
| 0x25b5 | にい　かずお |
| 0x25ed | はせがわ　としき |

</details>
