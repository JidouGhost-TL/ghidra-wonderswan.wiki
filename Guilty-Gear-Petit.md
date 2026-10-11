# Guilty Gear Petit

**Japanese title:** GUILTY GEAR PETIT（ぎるてぃぎあ ぷち）

<a href="images/guilty-gear-petit/title-menus/f000202.png"><img src="images/guilty-gear-petit/title-menus/f000202.png" width="224" alt="Guilty Gear Petit screenshot"></a>

**Guilty Gear Petit** (Japanese: GUILTY GEAR PETIT) is a WonderSwan Color game. **Release:** Japan: 25 January 2001. It was developed by Arc System Works and published by Sammy. The cartridge header declares battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `6d8f8fd330f32374b55cf6b998196a7db2131073`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/guilty-gear-petit/opening/f000052.png"><img src="images/guilty-gear-petit/opening/f000052.png" width="224" alt="Guilty Gear Petit screenshot"></a> <a href="images/guilty-gear-petit/opening/f000520.png"><img src="images/guilty-gear-petit/opening/f000520.png" width="224" alt="Guilty Gear Petit screenshot"></a> <a href="images/guilty-gear-petit/title-menus/f000202.png"><img src="images/guilty-gear-petit/title-menus/f000202.png" width="224" alt="Guilty Gear Petit screenshot"></a> <a href="images/guilty-gear-petit/opening/f001756.png"><img src="images/guilty-gear-petit/opening/f001756.png" width="224" alt="Guilty Gear Petit screenshot"></a> <a href="images/guilty-gear-petit/opening/f002476.png"><img src="images/guilty-gear-petit/opening/f002476.png" width="224" alt="Guilty Gear Petit screenshot"></a> <a href="images/guilty-gear-petit/opening/f003078.png"><img src="images/guilty-gear-petit/opening/f003078.png" width="224" alt="Guilty Gear Petit screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 57 pictures: [screenshot gallery](Guilty-Gear-Petit-Screenshots).

## Link play

Two players can play against each other with two consoles and a link cable.
**Tested with two consoles:** linked play works in the ghidra-wonderswan emulator (two emulated consoles connected by an emulated cable, not real hardware). These tests used prepared input; this is not a live two-player emulator setup.

Screenshots from the two-console test:

<table>
<tr><td valign="top"><a href="images/guilty-gear-petit/link-play/consoleA.png"><img src="images/guilty-gear-petit/link-play/consoleA.png" width="224" alt="Console A: round lost"></a><br><sub>Console A: round lost</sub></td><td valign="top"><a href="images/guilty-gear-petit/link-play/consoleB.png"><img src="images/guilty-gear-petit/link-play/consoleB.png" width="224" alt="Console B: round won (the same round)"></a><br><sub>Console B: round won (the same round)</sub></td><td valign="top"><a href="images/guilty-gear-petit/link-play/consoleA-2.png"><img src="images/guilty-gear-petit/link-play/consoleA-2.png" width="224" alt="Console A: round two in progress"></a><br><sub>Console A: round two in progress</sub></td></tr>
<tr><td valign="top"><a href="images/guilty-gear-petit/link-play/consoleB-2.png"><img src="images/guilty-gear-petit/link-play/consoleB-2.png" width="224" alt="Console B: the same round"></a><br><sub>Console B: the same round</sub></td></tr>
</table>


## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. The emulators took different code paths in this sample. Possible cause of the difference: interrupt timing. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - System: SDK boot code (shows the 'colour-only' warning screen when a WonderSwan Color game is started on a monochrome WonderSwan); graphics for the colour-only warning screen (tile set used by the monochrome fallback); graphics for the colour-only warning screen (the part shared by the older tile sets).

<details><summary>Library routines found in this ROM (1)</summary>

| Routine | ROM offset |
|---|---|
| sdk_display_mono_fallback | 0x141d5c |

</details>

- **Code analysis:** analysis incomplete; only 24 functions identified so far. How much of the game's code that covers is not known yet.
- **Button state in RAM:** `024e` (held, 2 bytes), `0250` (other, 2 bytes), `0252` (held, 2 bytes), `0254` (held|other, 1 byte), `0255` (held|other, 1 byte), `1026` (held, 2 bytes), `1028` (other, 2 bytes), `10a6` (held, 1 byte), `10a7` (held, 1 byte), `10a8` (changed, 1 byte), `10a9` (changed, 1 byte), `10aa` (held, 1 byte), `10ab` (held, 1 byte), `10ac` (changed, 1 byte), `10ad` (changed, 1 byte), `2229` (held, 1 byte), `222a` (held, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 2 MiB (16 Mbit), Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `6d8f8fd330f32374b55cf6b998196a7db2131073`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [3](https://de.wikipedia.org/wiki/Liste_der_WonderSwan-Spiele) [4](https://tasvideos.org/Games/1965).
