# Sennou Millennium

**Japanese title:** 線脳 MILLENNIUM（せんのう みれにあむ）

<a href="images/sennou-millennium/title-menus/f000468.png"><img src="images/sennou-millennium/title-menus/f000468.png" width="224" alt="Sennou Millennium screenshot"></a>

**Sennou Millennium** (Japanese: 線脳 MILLENNIUM) is a WonderSwan game. **Release:** Japan: 16 March 2000. It was probably developed by Kouyousha and published by Bandai. It saves to [EEPROM](Glossary#eeprom) on the cartridge (128 bytes). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `708288e70b3186f6c0ef07acaef1b50fe6b7ab22`).

**What's documented here:** its online (WonderGate) features; developer leftovers found in the code; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Hidden features and debug menus](#hidden-features-and-debug-menus) · [Online features](#online-features) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/sennou-millennium/opening/f000906.png"><img src="images/sennou-millennium/opening/f000906.png" width="224" alt="Sennou Millennium screenshot"></a> <a href="images/sennou-millennium/opening/f001190.png"><img src="images/sennou-millennium/opening/f001190.png" width="224" alt="Sennou Millennium screenshot"></a> <a href="images/sennou-millennium/title-menus/f000468.png"><img src="images/sennou-millennium/title-menus/f000468.png" width="224" alt="Sennou Millennium screenshot"></a> <a href="images/sennou-millennium/opening/f001376.png"><img src="images/sennou-millennium/opening/f001376.png" width="224" alt="Sennou Millennium screenshot"></a> <a href="images/sennou-millennium/opening/f011286.png"><img src="images/sennou-millennium/opening/f011286.png" width="224" alt="Sennou Millennium screenshot"></a> <a href="images/sennou-millennium/title-menus/f000938.png"><img src="images/sennou-millennium/title-menus/f000938.png" width="224" alt="Sennou Millennium screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 14 pictures: [screenshot gallery](Sennou-Millennium-Screenshots).

## Hidden features and debug menus

Developer leftovers found in the game code. None of them can be reached in the game yet, and there is no patch for them.

- **Not a debug feature (online ranking upload text)**: The text that looked like developer output is part of the internet message the game builds when it uploads scores to the online ranking through the WonderGate (mobile phone link). It is normal game code, not a hidden feature. (removed; only traces are left)

## Online features

Features that used the [WonderGate](Glossary#wondergate) mobile adapter. The original service is shut down; the last column says how hard it would be to make each one work again with a replacement server.

| Feature | Needs data from the server | Could it work again? |
|---|---|---|
| ranking submit | yes | with moderate work |

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START). Its code checks X3, Y1, Y4, A, B, START individually; X1, X2, X4, Y2, Y3 are read but no individual check for them was found.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick)); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (1)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x0f0792 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 151 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `0100` (held, 1 byte), `0101` (held, 1 byte), `0190` (held, 1 byte), `0191` (held, 1 byte), `0192` (just pressed, 1 byte), `0193` (just pressed, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4.
- **ROM:** 1 MB (8 Mbit), Bandai 2001 mapper; SHA-1 `708288e70b3186f6c0ef07acaef1b50fe6b7ab22`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games).

<details><summary>Text found in the ROM (4 strings: debug messages 1, library 3)</summary>

| ROM offset | Text |
|---|---|
| 0xce791 | 錻閂韲陜鯣馼ttp://wgg01.channel.or.jp/service/swan-ranking/sen-know |
| 0xce924 | User-Agent: SWAN/1.0 |
| 0xce93a | Content-Type: application/x-www-form-urlencoded |
| 0xce96b | Content-Length: %d |

</details>
