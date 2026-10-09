# Lode Runner for WonderSwan

**Japanese title:** ロードランナー for ワンダースワン（ろーどらんなー ふぉー わんだーすわん）

<a href="images/lode-runner-for-wonderswan/title-menus/f000702.png"><img src="images/lode-runner-for-wonderswan/title-menus/f000702.png" width="224" alt="Lode Runner for WonderSwan screenshot"></a>

**Lode Runner for WonderSwan** (Japanese: ロードランナー for ワンダースワン) is a WonderSwan game. **Release:** Japan: 20 April 2000. It was probably developed by Aisystem Tokyo and published by Banpresto. It saves to [EEPROM](Glossary#eeprom) on the cartridge (2 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `847f51592f181aa68061900700149b86cdba651b`).

**What's documented here:** its online (WonderGate) features; screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Online features](#online-features) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/lode-runner-for-wonderswan/opening/f000092.png"><img src="images/lode-runner-for-wonderswan/opening/f000092.png" width="224" alt="Lode Runner for WonderSwan screenshot"></a> <a href="images/lode-runner-for-wonderswan/opening/f000534.png"><img src="images/lode-runner-for-wonderswan/opening/f000534.png" width="224" alt="Lode Runner for WonderSwan screenshot"></a> <a href="images/lode-runner-for-wonderswan/opening/f003004.png"><img src="images/lode-runner-for-wonderswan/opening/f003004.png" width="224" alt="Lode Runner for WonderSwan screenshot"></a> <a href="images/lode-runner-for-wonderswan/opening/f003350.png"><img src="images/lode-runner-for-wonderswan/opening/f003350.png" width="224" alt="Lode Runner for WonderSwan screenshot"></a> <a href="images/lode-runner-for-wonderswan/opening/f003530.png"><img src="images/lode-runner-for-wonderswan/opening/f003530.png" width="224" alt="Lode Runner for WonderSwan screenshot"></a> <a href="images/lode-runner-for-wonderswan/opening/f003812.png"><img src="images/lode-runner-for-wonderswan/opening/f003812.png" width="224" alt="Lode Runner for WonderSwan screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 23 pictures: [screenshot gallery](Lode-Runner-for-WonderSwan-Screenshots).

## Online features

Features that used the [WonderGate](Glossary#wondergate) mobile adapter. The original service is shut down; the last column says how hard it would be to make each one work again with a replacement server.

| Feature | Needs data from the server | Could it work again? |
|---|---|---|
| map download: GET mapdata/<name>; binary store unconfirmed | yes | with moderate work |
| map list download: filelist.txt lines to 50x16B slots ES:0x1000; LOCATION redirect-follow | yes | with moderate work |

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Save (EEPROM): SDK save library (reads a word from the WonderSwan's built-in EEPROM (monochrome-mode version)); SDK save library (standard build) (unlocks the cartridge save EEPROM for writing (write-enable); reads a word from the save EEPROM in the cartridge; writes a word to the save EEPROM in the cartridge; writes a word to the WonderSwan's built-in EEPROM).

<details><summary>Library routines found in this ROM (5)</summary>

| Routine | ROM offset |
|---|---|
| ws_eeprom_read_word_internal | 0x08ba0e |
| ws_eeprom_write_word_internal | 0x08ba3b |
| ws_eeprom_write_unlock | 0x08ba7d |
| ws_eeprom_read_word | 0x08bada |
| ws_eeprom_write_word | 0x08bb80 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 213 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `0127` (held, 1 byte), `0128` (just pressed, 1 byte), `0129` (auto-repeat, 1 byte), `012b` (held, 1 byte), `012c` (just pressed, 1 byte), `012d` (auto-repeat, 1 byte), `012f` (held, 1 byte), `0130` (just pressed, 1 byte), `0131` (auto-repeat, 1 byte), `032f` (held, 1 byte), `0330` (held, 1 byte), `0331` (just pressed, 1 byte), `0332` (just pressed, 1 byte), `0333` (held, 1 byte), `0334` (held, 1 byte); bit values (hex): 1=X1, 2=X2, 4=X3, 8=X4.
- **ROM:** 1 MB (4 Mbit), Bandai 2001 mapper; SHA-1 `847f51592f181aa68061900700149b86cdba651b`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games).

<details><summary>Text found in the ROM (1 strings: library 1)</summary>

| ROM offset | Text |
|---|---|
| 0x8aa85 | wgg01.channel.or.jp |

</details>
