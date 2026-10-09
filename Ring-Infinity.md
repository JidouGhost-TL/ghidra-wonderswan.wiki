# Ring Infinity

**Japanese title:** リング∞（りんぐ いんふぃにてぃ）

<a href="images/ring-infinity/title-menus/f000466.png"><img src="images/ring-infinity/title-menus/f000466.png" width="224" alt="Ring Infinity screenshot"></a>

**Ring Infinity** (Japanese: リング∞) is a WonderSwan game. **Release:** Japan: 10 August 2000. It was developed and published by Kadokawa Shoten. It saves to [EEPROM](Glossary#eeprom) on the cartridge (2 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `9896d93c97381dc06b6f044de6c9bd112ca0c94b`).

**What's documented here:** its online (WonderGate) features; screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Online features](#online-features) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/ring-infinity/opening/f000002.png"><img src="images/ring-infinity/opening/f000002.png" width="224" alt="Ring Infinity screenshot"></a> <a href="images/ring-infinity/opening/f000112.png"><img src="images/ring-infinity/opening/f000112.png" width="224" alt="Ring Infinity screenshot"></a> <a href="images/ring-infinity/title-menus/f000316.png"><img src="images/ring-infinity/title-menus/f000316.png" width="224" alt="Ring Infinity screenshot"></a> <a href="images/ring-infinity/title-menus/f000466.png"><img src="images/ring-infinity/title-menus/f000466.png" width="224" alt="Ring Infinity screenshot"></a> <a href="images/ring-infinity/title-menus/f001172.png"><img src="images/ring-infinity/title-menus/f001172.png" width="224" alt="Ring Infinity screenshot"></a> <a href="images/ring-infinity/title-menus/f002736.png"><img src="images/ring-infinity/title-menus/f002736.png" width="224" alt="Ring Infinity screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 9 pictures: [screenshot gallery](Ring-Infinity-Screenshots).

## Online features

Features that used the [WonderGate](Glossary#wondergate) mobile adapter. The original service is shut down; the last column says how hard it would be to make each one work again with a replacement server.

| Feature | Needs data from the server | Could it work again? |
|---|---|---|
| checkin get | no | easily |

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START). Its code checks X3, X4, Y1, Y2, Y3, Y4, B, START individually; X1, X2, A are read but no individual check for them was found.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Other: shared game-engine routine (smoothly moves the screen scroll between two positions over time).
- **Code analysis:** our Ghidra analysis of this ROM currently identifies 143 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `0406` (just pressed, 2 bytes), `0408` (held, 2 bytes); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 4 MB (32 Mbit), Bandai 2001 mapper; SHA-1 `9896d93c97381dc06b6f044de6c9bd112ca0c94b`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games) [3](https://vgcollect.com/item/175023).

<details><summary>Text found in the ROM (3 strings: library 3)</summary>

| ROM offset | Text |
|---|---|
| 0x34d11d | wgg02.channel.or.jp |
| 0x34d162 | Host: wgg02.channel.or.jp |
| 0x34d17d | User-Agent: SWAN/1.0 |

</details>
