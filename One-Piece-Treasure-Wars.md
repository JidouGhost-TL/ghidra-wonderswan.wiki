# One Piece: Treasure Wars

**Japanese title:** From TV animation ONE PIECE トレジャーウォーズ（ふろむ てぃーぶい あにめーしょん わんぴーす とれじゃーうぉーず）

<a href="images/one-piece-treasure-wars/title-menus/f000408.png"><img src="images/one-piece-treasure-wars/title-menus/f000408.png" width="224" alt="One Piece: Treasure Wars screenshot"></a>

**One Piece: Treasure Wars** (Japanese: From TV animation ONE PIECE トレジャーウォーズ) is a WonderSwan Color game. **Release:** Japan: 3 January 2002. It was developed by Graphic Research and published by Bandai. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan, revision 1 ([retail ROM](Glossary#retail-rom) SHA-1 `55088795164170c24b243a1b572506f123064c0f`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/one-piece-treasure-wars/opening/f000110.png"><img src="images/one-piece-treasure-wars/opening/f000110.png" width="224" alt="One Piece: Treasure Wars screenshot"></a> <a href="images/one-piece-treasure-wars/opening/f000428.png"><img src="images/one-piece-treasure-wars/opening/f000428.png" width="224" alt="One Piece: Treasure Wars screenshot"></a> <a href="images/one-piece-treasure-wars/opening/f002284.png"><img src="images/one-piece-treasure-wars/opening/f002284.png" width="224" alt="One Piece: Treasure Wars screenshot"></a> <a href="images/one-piece-treasure-wars/opening/f004018.png"><img src="images/one-piece-treasure-wars/opening/f004018.png" width="224" alt="One Piece: Treasure Wars screenshot"></a> <a href="images/one-piece-treasure-wars/opening/f004108.png"><img src="images/one-piece-treasure-wars/opening/f004108.png" width="224" alt="One Piece: Treasure Wars screenshot"></a> <a href="images/one-piece-treasure-wars/opening/f004260.png"><img src="images/one-piece-treasure-wars/opening/f004260.png" width="224" alt="One Piece: Treasure Wars screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 22 pictures: [screenshot gallery](One-Piece-Treasure-Wars-Screenshots).

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START). Its code checks X1, X2, X3, X4, Y1, Y2, Y3, Y4, START individually; A, B are read but no individual check for them was found.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. Possible cause of the difference: a hardware detail our emulator does not model yet. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Save (EEPROM): SDK save library (reads a word from the WonderSwan's built-in EEPROM (monochrome-mode version)); SDK save library (standard build) (unlocks the cartridge save EEPROM for writing (write-enable); reads a word from the save EEPROM in the cartridge; writes a word to the save EEPROM in the cartridge; writes a word to the WonderSwan's built-in EEPROM).

<details><summary>Library routines found in this ROM (11)</summary>

| Routine | ROM offset |
|---|---|
| ws_eeprom_read_word_internal | 0x3ff2ea |
| ws_eeprom_write_word_internal | 0x3ff317 |
| ws_eeprom_read_word | 0x3ff3b5 |
| ws_eeprom_write_word | 0x3ff45b |
| ws_eeprom_write_unlock | 0x3ff359 |
| sdk_ieep_registry_find | 0x3ff16e |
| sdk_ieep_registry_find | 0x3ff68e |
| sdk_ieep_registry_pick_slot | 0x3ff230 |
| sdk_ieep_registry_pick_slot | 0x3ff750 |
| sdk_ieep_registry_update_rank | 0x3ff199 |
| sdk_ieep_registry_update_rank | 0x3ff6b9 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 639 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `012a` (held, 2 bytes), `012c` (held, 1 byte), `012d` (held, 1 byte), `012e` (held, 2 bytes), `0132` (just pressed, 2 bytes), `0134` (just pressed, 1 byte), `0135` (just pressed, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START.
- **ROM:** 4 MB (32 Mbit), Bandai 2001 mapper; SHA-1 `55088795164170c24b243a1b572506f123064c0f`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [3](https://wonderswan.fandom.com/wiki/List_of_WonderSwan_Color_titles).

<details><summary>Text found in the ROM (17 strings: staff credits 17)</summary>

| ROM offset | Text |
|---|---|
| 0x36a2a8 | せいさくスタッフ |
| 0x36a2bc | プロデューサー： |
| 0x36a2f2 | 企画・ディレクター： |
| 0x36a340 | 制作サポート： |
| 0x36a3a8 | メインプログラム： |
| 0x36a3de | プログラム： |
| 0x36a476 | グラフィックチーフ： |
| 0x36a4a2 | 伊藤　しのぶ |
| 0x36a4b2 | グラフィック： |
| 0x36a51c | サウンド： |
| 0x36a54c | イベント協力： |
| 0x36a6b0 | ■東映アニメーション |
| 0x36a72e | ■スタジオ・スタット |
| 0x36a7d2 | ■開発 |
| 0x36a7da | グラフィックリサーチ株式会社 |
| 0x36a7fa | ■企画・販売 |
| 0x36a808 | 株式会社バンダイ |

</details>
