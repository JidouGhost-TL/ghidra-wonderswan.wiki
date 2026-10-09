# Final Fantasy

**Japanese title:** ファイナルファンタジー（ふぁいなるふぁんたじー）

<a href="images/final-fantasy/title-menus/f000420.png"><img src="images/final-fantasy/title-menus/f000420.png" width="224" alt="Final Fantasy screenshot"></a>

**Final Fantasy** (Japanese: ファイナルファンタジー) is a WonderSwan Color game. **Release:** Japan: 9 December 2000. It was developed by Square and published by Squaresoft. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `26628eb76c16880b6faf2e706778d91a60144078`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/final-fantasy/opening/f001152.png"><img src="images/final-fantasy/opening/f001152.png" width="224" alt="Final Fantasy screenshot"></a> <a href="images/final-fantasy/opening/f002052.png"><img src="images/final-fantasy/opening/f002052.png" width="224" alt="Final Fantasy screenshot"></a> <a href="images/final-fantasy/opening/f002412.png"><img src="images/final-fantasy/opening/f002412.png" width="224" alt="Final Fantasy screenshot"></a> <a href="images/final-fantasy/opening/f003454.png"><img src="images/final-fantasy/opening/f003454.png" width="224" alt="Final Fantasy screenshot"></a> <a href="images/final-fantasy/opening/f004504.png"><img src="images/final-fantasy/opening/f004504.png" width="224" alt="Final Fantasy screenshot"></a> <a href="images/final-fantasy/opening/f005584.png"><img src="images/final-fantasy/opening/f005584.png" width="224" alt="Final Fantasy screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 16 pictures: [screenshot gallery](Final-Fantasy-Screenshots).

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START). Its code checks X1, X2, X3, X4, A, B, START individually; Y1, Y2, Y3, Y4 are read but no individual check for them was found.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick)); sound driver data (volume lookup table plus eight vibrato patterns).
  - System: SDK boot code (shows the 'colour-only' warning screen when a WonderSwan Color game is started on a monochrome WonderSwan); graphics for the colour-only warning screen (tile set used by the monochrome fallback); graphics for the colour-only warning screen (the part shared by the older tile sets).

<details><summary>Library routines found in this ROM (2)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x3f38ca |
| sdk_display_mono_fallback | 0x3f0053 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 34 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `015c` (held, 2 bytes), `015e` (previous frame, 2 bytes), `0160` (just pressed, 2 bytes), `0162` (just released, 2 bytes), `0164` (auto-repeat, 2 bytes); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 4 MB (32 Mbit), Bandai 2001 mapper; SHA-1 `26628eb76c16880b6faf2e706778d91a60144078`.
- **Sources** for the release date and developer: [1](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [2](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [3](https://www.mobygames.com/game/37334/final-fantasy/releases/) [4](https://www.suruga-ya.com/en/products?category=20109&keyword=&person_name=&series=FINAL%20FANTASY%20Series&maker=Square) [5](https://kotaku.com/games/final-fantasy--1?startIndex=150) [6](https://en.bdjogos.com.br/game.php?id=6915).

<details><summary>Text found in the ROM (1 strings: version 1)</summary>

| ROM offset | Text |
|---|---|
| 0x3f1080 | FF1_SAVE_VER_008FF1DG-SRAM_ID/01F1 |

</details>
