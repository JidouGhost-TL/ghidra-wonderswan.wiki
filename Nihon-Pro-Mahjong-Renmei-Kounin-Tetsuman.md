# Nihon Pro Mahjong Renmei Kounin: Tetsuman

**Japanese title:** 日本プロ麻雀連盟公認 徹萬（にほんぷろまーじゃんれんめいこうにん てつまん）

<a href="images/nihon-pro-mahjong-renmei-kounin-tetsuman/title-menus/f000196.png"><img src="images/nihon-pro-mahjong-renmei-kounin-tetsuman/title-menus/f000196.png" width="224" alt="Nihon Pro Mahjong Renmei Kounin: Tetsuman screenshot"></a>

**Nihon Pro Mahjong Renmei Kounin: Tetsuman** (Japanese: 日本プロ麻雀連盟公認 徹萬) is a WonderSwan game. **Release:** Japan: 15 July 1999. It was developed by Chat Noir and published by Kaga Tech. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan, revision 2 ([retail ROM](Glossary#retail-rom) SHA-1 `4eefc5a51008c2ab33e8d04064ec9bdcbc03d036`).

**What's documented here:** a map of the save data; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Save data](#save-data) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/nihon-pro-mahjong-renmei-kounin-tetsuman/opening/f000078.png"><img src="images/nihon-pro-mahjong-renmei-kounin-tetsuman/opening/f000078.png" width="224" alt="Nihon Pro Mahjong Renmei Kounin: Tetsuman screenshot"></a> <a href="images/nihon-pro-mahjong-renmei-kounin-tetsuman/title-menus/f000196.png"><img src="images/nihon-pro-mahjong-renmei-kounin-tetsuman/title-menus/f000196.png" width="224" alt="Nihon Pro Mahjong Renmei Kounin: Tetsuman screenshot"></a> <a href="images/nihon-pro-mahjong-renmei-kounin-tetsuman/title-menus/f000294.png"><img src="images/nihon-pro-mahjong-renmei-kounin-tetsuman/title-menus/f000294.png" width="224" alt="Nihon Pro Mahjong Renmei Kounin: Tetsuman screenshot"></a> <a href="images/nihon-pro-mahjong-renmei-kounin-tetsuman/title-menus/f000544.png"><img src="images/nihon-pro-mahjong-renmei-kounin-tetsuman/title-menus/f000544.png" width="224" alt="Nihon Pro Mahjong Renmei Kounin: Tetsuman screenshot"></a> <a href="images/nihon-pro-mahjong-renmei-kounin-tetsuman/title-menus/f000670.png"><img src="images/nihon-pro-mahjong-renmei-kounin-tetsuman/title-menus/f000670.png" width="224" alt="Nihon Pro Mahjong Renmei Kounin: Tetsuman screenshot"></a> <a href="images/nihon-pro-mahjong-renmei-kounin-tetsuman/title-menus/f001280.png"><img src="images/nihon-pro-mahjong-renmei-kounin-tetsuman/title-menus/f001280.png" width="224" alt="Nihon Pro Mahjong Renmei Kounin: Tetsuman screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 9 pictures: [screenshot gallery](Nihon-Pro-Mahjong-Renmei-Kounin-Tetsuman-Screenshots).

## Save data


**Checksum:** A negated 16-bit word sum is stored at record +0x1D2 so that all 0xEA words of the 0x1D4-byte record add up to 0 modulo 0x10000; there is also a magic word 0x5200 at +0x1D0. It is written at 4800:1d51 and checked at 4800:1cd7/1d22. Verified by recomputing it over real saves made by playing.

**What the save holds:** 68 fields are mapped, including record copy A, record copy B, newest copy index, working record, player name, player gender, opt bgm, opt after riichi, tickets, opponent order, magic, checksum.

**How to save and load:**

- The game saves by itself; there is no save menu. It saves after you enter your name and gender, every time you change a setting, and repeatedly during a game (at the start of every hand and after moves).
- The save is kept in the cartridge's battery memory, as two copies that are written in turn.
- To load, just switch the game on: with a save it goes straight to the main menu showing your name and tickets; without one it starts at the name-entry screen.
- The state of an unfinished master-match game is stored as well.
- "データ消去" on the main menu starts a new player from name entry, replacing the save.

**Save file made by playing** (a real save, made the normal way and checked by switching the game off and on): [cartridge SRAM (32,768 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/saves/nihon-pro-mahjong-renmei-kounin-tetsuman/nihon-pro-mahjong-renmei-kounin-tetsuman.sram). Load it as the game's save memory in your emulator or flash cart; it is a raw copy, the same size as the chip.

**Detailed map of the saved fields traced so far: [Nihon Pro Mahjong Renmei Kounin: Tetsuman save map](Nihon-Pro-Mahjong-Renmei-Kounin-Tetsuman-Save-map)**

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. Possible cause of the difference: interrupt timing. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Save (EEPROM): SDK save library (reads a word from the WonderSwan's built-in EEPROM (monochrome-mode version)); SDK save library (standard build) (unlocks the cartridge save EEPROM for writing (write-enable); reads a word from the save EEPROM in the cartridge; writes a word to the save EEPROM in the cartridge; writes a word to the WonderSwan's built-in EEPROM).
  - Sound: SDK sound driver (starts playback of a sampled voice clip stored in a ROM bank; stops sampled voice playback); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (9)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_start_banked_voice | 0x0f091e |
| sdk_sound_stop_voice | 0x0f099b |
| ws_eeprom_read_word_internal | 0x0feae2 |
| ws_eeprom_write_word_internal | 0x0feb0f |
| ws_eeprom_write_unlock | 0x0feb51 |
| ws_eeprom_read_word | 0x0febae |
| ws_eeprom_write_word | 0x0fec54 |
| _LDIVU | 0x057c4a |
| _LMUL | 0x057be4 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 418 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `041e` (held, 1 byte), `041f` (held, 1 byte), `0ef8` (held, 1 byte), `0ef9` (held, 1 byte), `0efc` (held, 1 byte), `0efd` (held, 1 byte), `0f00` (held, 1 byte), `0f01` (held, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4.
- **ROM:** 1 MB (8 Mbit), Bandai 2001 mapper; SHA-1 `4eefc5a51008c2ab33e8d04064ec9bdcbc03d036`.
- **Sources** for the release date and developer: [1](https://en.wikipedia.org/wiki/List_of_WonderSwan_games) [2](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧).

<details><summary>Text found in the ROM (1 strings: copyright notices 1)</summary>

| ROM offset | Text |
|---|---|
| 0x5871c | Copyright (c) 1995 Chatnoir, Inc. |

</details>
