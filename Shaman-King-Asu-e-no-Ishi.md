# Shaman King: Asu e no Ishi

**Japanese title:** シャーマンキング 未来への意志（しゃーまんきんぐ あすへのいし）

<a href="images/shaman-king-asu-e-no-ishi/title-menus/f000402.png"><img src="images/shaman-king-asu-e-no-ishi/title-menus/f000402.png" width="224" alt="Shaman King: Asu e no Ishi screenshot"></a>

**Shaman King: Asu e no Ishi** (Japanese: シャーマンキング 未来への意志) is a WonderSwan Color game. **Release:** Japan: 29 August 2002. It was developed by Graphic Research and published by Bandai. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan, revision 1 ([retail ROM](Glossary#retail-rom) SHA-1 `473195666a633573c777d3be98d7e8f46569c84b`).

**What's documented here:** a map of the save data; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Save data](#save-data) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/shaman-king-asu-e-no-ishi/opening/f000082.png"><img src="images/shaman-king-asu-e-no-ishi/opening/f000082.png" width="224" alt="Shaman King: Asu e no Ishi screenshot"></a> <a href="images/shaman-king-asu-e-no-ishi/opening/f001038.png"><img src="images/shaman-king-asu-e-no-ishi/opening/f001038.png" width="224" alt="Shaman King: Asu e no Ishi screenshot"></a> <a href="images/shaman-king-asu-e-no-ishi/opening/f001398.png"><img src="images/shaman-king-asu-e-no-ishi/opening/f001398.png" width="224" alt="Shaman King: Asu e no Ishi screenshot"></a> <a href="images/shaman-king-asu-e-no-ishi/opening/f001938.png"><img src="images/shaman-king-asu-e-no-ishi/opening/f001938.png" width="224" alt="Shaman King: Asu e no Ishi screenshot"></a> <a href="images/shaman-king-asu-e-no-ishi/opening/f003398.png"><img src="images/shaman-king-asu-e-no-ishi/opening/f003398.png" width="224" alt="Shaman King: Asu e no Ishi screenshot"></a> <a href="images/shaman-king-asu-e-no-ishi/opening/f006212.png"><img src="images/shaman-king-asu-e-no-ishi/opening/f006212.png" width="224" alt="Shaman King: Asu e no Ishi screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 11 pictures: [screenshot gallery](Shaman-King-Asu-e-no-Ishi-Screenshots).

## Save data


No checksum over the save blocks was found.

Save code ([segment:offset](Glossary#addresses-c0002837-0x0500-0x32078a)): writes `4000:0255`; reads not found.

**What the save holds:** 5 fields are mapped; their meanings are not named yet.

**Detailed map of the saved fields traced so far: [Shaman King: Asu e no Ishi save map](Shaman-King-Asu-e-no-Ishi-Save-map)**

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START). Its code checks X1, X2, X3, X4, Y2, A, B, START individually; Y1, Y3, Y4 are read but no individual check for them was found.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Save (EEPROM): SDK save library (reads a word from the WonderSwan's built-in EEPROM (monochrome-mode version)); SDK save library (standard build) (unlocks the cartridge save EEPROM for writing (write-enable); reads a word from the save EEPROM in the cartridge; writes a word to the save EEPROM in the cartridge; writes a word to the WonderSwan's built-in EEPROM).

<details><summary>Library routines found in this ROM (5)</summary>

| Routine | ROM offset |
|---|---|
| ws_eeprom_read_word_internal | 0x3ff2ea |
| ws_eeprom_write_word_internal | 0x3ff317 |
| ws_eeprom_read_word | 0x3ff3b5 |
| ws_eeprom_write_word | 0x3ff45b |
| ws_eeprom_write_unlock | 0x3ff359 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 246 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `0128` (held, 2 bytes), `012a` (held, 1 byte), `012b` (held, 1 byte), `012c` (held, 2 bytes), `0130` (just pressed, 2 bytes), `0132` (just pressed, 1 byte), `0133` (just pressed, 1 byte), `0134` (held, 1 byte), `0136` (held, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 4 MB (32 Mbit), Bandai 2001 mapper; SHA-1 `473195666a633573c777d3be98d7e8f46569c84b`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [3](https://img1.wsimg.com/blobby/go/90627e89-ffc8-4a43-b7b8-8d0aa14bdb3a/Wonderswan%20Color%20Games%20List%20V1.1.pdf) [4](https://www.gorser.com/top-100-wonderswan-color-games/).

<details><summary>Text found in the ROM (8 strings: staff credits 8)</summary>

| ROM offset | Text |
|---|---|
| 0x30d5eb | ﾖ製作協力 |
| 0x30d5f6 | 　ＸＥＢＥＣ |
| 0x30d606 | キングレコード |
| 0x30d640 | kﾖデバッグチーム |
| 0x30d65a | スタジオスタット |
| 0x30d694 | 　グラフィックリサーチ株式会社 |
| 0x30d6b5 | ﾜﾖ企画・販売 |
| 0x30d6cb | 株式会社バンダイ |

</details>
