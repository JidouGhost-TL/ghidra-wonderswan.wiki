# Clock Tower for WonderSwan

**Japanese title:** クロックタワー for ワンダースワン（くろっくたわー ふぉー わんだーすわん）

<a href="images/clock-tower-for-wonderswan/title-menus/f000718.png"><img src="images/clock-tower-for-wonderswan/title-menus/f000718.png" width="224" alt="Clock Tower for WonderSwan screenshot"></a>

**Clock Tower for WonderSwan** (Japanese: クロックタワー for ワンダースワン) is a WonderSwan game. **Release:** Japan: 9 December 1999. It was developed by Human Entertainment and published by Kaga Tech. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan, revision 1 ([retail ROM](Glossary#retail-rom) SHA-1 `db9b3308336b59aeff7bd173d687953a37739381`).

**What's documented here:** developer leftovers found in the code; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Hidden features and debug menus](#hidden-features-and-debug-menus) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/clock-tower-for-wonderswan/opening/f000120.png"><img src="images/clock-tower-for-wonderswan/opening/f000120.png" width="224" alt="Clock Tower for WonderSwan screenshot"></a> <a href="images/clock-tower-for-wonderswan/opening/f000374.png"><img src="images/clock-tower-for-wonderswan/opening/f000374.png" width="224" alt="Clock Tower for WonderSwan screenshot"></a> <a href="images/clock-tower-for-wonderswan/title-menus/f000718.png"><img src="images/clock-tower-for-wonderswan/title-menus/f000718.png" width="224" alt="Clock Tower for WonderSwan screenshot"></a> <a href="images/clock-tower-for-wonderswan/title-menus/f000300.png"><img src="images/clock-tower-for-wonderswan/title-menus/f000300.png" width="224" alt="Clock Tower for WonderSwan screenshot"></a> <a href="images/clock-tower-for-wonderswan/title-menus/f000554.png"><img src="images/clock-tower-for-wonderswan/title-menus/f000554.png" width="224" alt="Clock Tower for WonderSwan screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 40 pictures: [screenshot gallery](Clock-Tower-for-WonderSwan-Screenshots).

## Hidden features and debug menus

Developer leftovers found in the game code. None of them can be reached in the game yet, and there is no patch for them.

- **Developer picture paths in the title data (not a feature)**: Not a debug feature: the title-screen data still names the developers' original picture files for the logos and title screen (in a TITLE folder). The normal start-up reads this data, so nothing extra appears on screen. (works on the unmodified game)

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START). Its code checks X1, X2, X3, X4, Y2, Y4, A, B, START individually; Y1, Y3 are read but no individual check for them was found.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **Code analysis:** our Ghidra analysis of this ROM currently identifies 393 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `0200` (held, 2 bytes), `0202` (previous frame, 2 bytes), `0204` (just pressed, 2 bytes), `19b0` (held, 1 byte), `19b1` (held, 1 byte), `19b6` (just pressed, 1 byte), `19b7` (just pressed, 1 byte), `119b0` (held, 1 byte), `119b1` (held, 1 byte), `119b6` (just pressed, 1 byte), `119b7` (just pressed, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 4 MB (16 Mbit), Bandai 2001 mapper; SHA-1 `db9b3308336b59aeff7bd173d687953a37739381`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/%E3%83%AF%E3%83%B3%E3%83%80%E3%83%BC%E3%82%B9%E3%83%AF%E3%83%B3%E3%81%AE%E3%82%B2%E3%83%BC%E3%83%A0%E3%82%BF%E3%82%A4%E3%83%88%E3%83%AB%E4%B8%80%E8%A6%A7) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games) [3](https://gamefaqs.gamespot.com/company/12862-).

<details><summary>Text found in the ROM (4 strings: debug messages 4)</summary>

| ROM offset | Text |
|---|---|
| 0x3a14dc | TITLE\NAGLOGO.BMP |
| 0x3a153c | TITLE\HUMANLOG.BMP |
| 0x3a1616 | TITLE\TITLE.BMP |
| 0x3a163a | TITLE\TITLE1.BMP |

</details>
