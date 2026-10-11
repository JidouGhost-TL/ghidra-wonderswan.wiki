# Tonpuusou

**Japanese title:** 東風荘（とんぷうそう）

<a href="images/tonpuusou/title-menus/f000802.png"><img src="images/tonpuusou/title-menus/f000802.png" width="224" alt="Tonpuusou screenshot"></a>

**Tonpuusou** (Japanese: 東風荘) is a WonderSwan Color game. **Release:** Japan: 28 June 2001. It was probably developed and published by Bandai. The cartridge header declares [EEPROM](Glossary#eeprom) on the cartridge (128 bytes). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `fb53c28bd48174d3829467f1ab81d3f87f9a7f5b`).

**What's documented here:** its online (WonderGate) features; screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Online features](#online-features) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/tonpuusou/opening/f000082.png"><img src="images/tonpuusou/opening/f000082.png" width="224" alt="Tonpuusou screenshot"></a> <a href="images/tonpuusou/opening/f001702.png"><img src="images/tonpuusou/opening/f001702.png" width="224" alt="Tonpuusou screenshot"></a> <a href="images/tonpuusou/opening/f003858.png"><img src="images/tonpuusou/opening/f003858.png" width="224" alt="Tonpuusou screenshot"></a> <a href="images/tonpuusou/opening/f003900.png"><img src="images/tonpuusou/opening/f003900.png" width="224" alt="Tonpuusou screenshot"></a> <a href="images/tonpuusou/opening/f005632.png"><img src="images/tonpuusou/opening/f005632.png" width="224" alt="Tonpuusou screenshot"></a> <a href="images/tonpuusou/opening/f007314.png"><img src="images/tonpuusou/opening/f007314.png" width="224" alt="Tonpuusou screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 39 pictures: [screenshot gallery](Tonpuusou-Screenshots).

## Online features

Features that used the [WonderGate](Glossary#wondergate) mobile adapter. The original service is shut down; the last column says how hard it would be to make each one work again with a replacement server.

| Feature | Needs data from the server | Could it work again? |
|---|---|---|
| ranking best3 | yes | with moderate work |
| rating fetch: getrate.cgi; fixed 45-byte body inferred; EEPROM rating. | yes | with moderate work |
| rating submit: setrate.cgi; fixed 45-byte body inferred; EEPROM rating. | yes | with moderate work |

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. The emulators took different code paths in this sample. Possible cause of the difference: a hardware detail our emulator does not model yet. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Save (EEPROM): SDK save library (standard build) (writes a word to the WonderSwan's built-in EEPROM).

<details><summary>Library routines found in this ROM (1)</summary>

| Routine | ROM offset |
|---|---|
| ws_eeprom_write_word_internal | 0x04040c |

</details>

- **Code analysis:** work in progress; 367 functions identified so far. How much of the game's code that covers is not known yet.
- **Button state in RAM:** `0325` (held, 1 byte), `0326` (just pressed, 1 byte), `0327` (auto-repeat, 1 byte), `0329` (held, 1 byte), `032a` (just pressed, 1 byte), `032b` (auto-repeat, 1 byte), `032d` (held, 1 byte), `032e` (just pressed, 1 byte), `032f` (auto-repeat, 1 byte); bit values (hex): 1=X1, 2=X2, 4=X3, 8=X4.
- **ROM:** 1 MiB (8 Mbit), Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `fb53c28bd48174d3829467f1ab81d3f87f9a7f5b`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [3](https://Gamefaqs.gamespot.com/wsc/580554-tonpuso/data).

<details><summary>Text found in the ROM (2 strings: library 2)</summary>

| ROM offset | Text |
|---|---|
| 0x4e720 | tongpuso.wgg.channel.or.jp |
| 0x4e7e9 | User-Agent: SWAN/1.0 |

</details>
