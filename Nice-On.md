# Nice On

**Japanese title:** ナイスオン（ないすおん）

<a href="images/nice-on/title-menus/f000942.png"><img src="images/nice-on/title-menus/f000942.png" width="224" alt="Nice On screenshot"></a>

**Nice On** (Japanese: ナイスオン) is a WonderSwan game. **Release:** Japan: 8 April 1999. It was developed by Aisystem Tokyo and published by Sammy. The cartridge header declares [EEPROM](Glossary#eeprom) on the cartridge (2 KB). This page documents one cartridge version. **Version:** Japan, revision 1 ([retail ROM](Glossary#retail-rom) SHA-1 `6a479ee45e69cd3d6cc6cdda5a60eff3077953b0`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/nice-on/opening/f000124.png"><img src="images/nice-on/opening/f000124.png" width="224" alt="Nice On screenshot"></a> <a href="images/nice-on/opening/f000478.png"><img src="images/nice-on/opening/f000478.png" width="224" alt="Nice On screenshot"></a> <a href="images/nice-on/title-menus/f000304.png"><img src="images/nice-on/title-menus/f000304.png" width="224" alt="Nice On screenshot"></a> <a href="images/nice-on/title-menus/f000916.png"><img src="images/nice-on/title-menus/f000916.png" width="224" alt="Nice On screenshot"></a> <a href="images/nice-on/title-menus/f000942.png"><img src="images/nice-on/title-menus/f000942.png" width="224" alt="Nice On screenshot"></a> <a href="images/nice-on/title-menus/f001036.png"><img src="images/nice-on/title-menus/f001036.png" width="224" alt="Nice On screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 23 pictures: [screenshot gallery](Nice-On-Screenshots).

## Link play

Two players can play against each other with two consoles and a link cable.
Modes: Multiplayer.
Menu text: Multiplayer/Entertainment/Penalty/Team/Ghost.
**Tested with two consoles:** linked play works in the ghidra-wonderswan emulator (two emulated consoles connected by an emulated cable). These tests used prepared input; this is not a live two-player emulator setup.

Screenshots from the two-console test:

<table>
<tr><td valign="top"><a href="images/nice-on/link-play/consoleA.png"><img src="images/nice-on/link-play/consoleA.png" width="224" alt="Console A: after its shot"></a><br><sub>Console A: after its shot</sub></td><td valign="top"><a href="images/nice-on/link-play/consoleB.png"><img src="images/nice-on/link-play/consoleB.png" width="224" alt="Console B: the same hole; now told it is its turn"></a><br><sub>Console B: the same hole; now told it is its turn</sub></td></tr>
</table>


## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START). Its code checks X1, X2, X3, X4, A, B, START individually; Y1, Y2, Y3, Y4 are read but no individual check for them was found.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **Code analysis:** work in progress; 230 functions identified so far. How much of the game's code that covers is not known yet.
- **Button state in RAM:** `063b` (held, 2 bytes), `063d` (held, 1 byte), `063e` (just pressed, 2 bytes); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 100=X1, 200=X2, 400=X3, 800=X4.
- **ROM:** 1 MiB (8 Mbit), Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `6a479ee45e69cd3d6cc6cdda5a60eff3077953b0`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/%E3%83%AF%E3%83%B3%E3%83%80%E3%83%BC%E3%82%B9%E3%83%AF%E3%83%B3%E3%81%AE%E3%82%B2%E3%83%BC%E3%83%A0%E3%82%BF%E3%82%A4%E3%83%88%E3%83%AB%E4%B8%80%E8%A6%A7) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games).
