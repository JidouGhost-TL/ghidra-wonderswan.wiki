# Sangokushi II for WonderSwan

**Japanese title:** 三國志II for ワンダースワン（さんごくし つー ふぉー わんだーすわん）

<a href="images/sangokushi-ii-for-wonderswan/title-menus/f001006.png"><img src="images/sangokushi-ii-for-wonderswan/title-menus/f001006.png" width="224" alt="Sangokushi II for WonderSwan screenshot"></a>

**Sangokushi II for WonderSwan** (Japanese: 三國志II for ワンダースワン) is a WonderSwan game. **Release:** Japan: 6 April 2000. It was developed and published by Koei. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `3e7492478059d142a6a41b40219eba0c688a8e3f`).

**What's documented here:** developer leftovers found in the code; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Hidden features and debug menus](#hidden-features-and-debug-menus) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/sangokushi-ii-for-wonderswan/opening/f000072.png"><img src="images/sangokushi-ii-for-wonderswan/opening/f000072.png" width="224" alt="Sangokushi II for WonderSwan screenshot"></a> <a href="images/sangokushi-ii-for-wonderswan/opening/f000826.png"><img src="images/sangokushi-ii-for-wonderswan/opening/f000826.png" width="224" alt="Sangokushi II for WonderSwan screenshot"></a> <a href="images/sangokushi-ii-for-wonderswan/title-menus/f001006.png"><img src="images/sangokushi-ii-for-wonderswan/title-menus/f001006.png" width="224" alt="Sangokushi II for WonderSwan screenshot"></a> <a href="images/sangokushi-ii-for-wonderswan/opening/f002154.png"><img src="images/sangokushi-ii-for-wonderswan/opening/f002154.png" width="224" alt="Sangokushi II for WonderSwan screenshot"></a> <a href="images/sangokushi-ii-for-wonderswan/opening/f002184.png"><img src="images/sangokushi-ii-for-wonderswan/opening/f002184.png" width="224" alt="Sangokushi II for WonderSwan screenshot"></a> <a href="images/sangokushi-ii-for-wonderswan/opening/f002246.png"><img src="images/sangokushi-ii-for-wonderswan/opening/f002246.png" width="224" alt="Sangokushi II for WonderSwan screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 16 pictures: [screenshot gallery](Sangokushi-II-for-WonderSwan-Screenshots).

## Hidden features and debug menus

Developer leftovers found in the game code. None of them can be reached in the game yet, and there is no patch for them.

- **Developer error message (ASSERT)**: The text "ASSERT! NO.%d" (with a number filled in) sits among the game's message texts. It was most likely a developer error message shown when an internal check failed. The code that would print it has not been found. (left in the code; no way in without a patch)
- **Ending debug label**: The text "ending debug" sits next to the ending and staff credit texts, along with fill-in number and name formats. It was most likely a developer label or message used while testing the ending. The code that would print it has not been found. (left in the code; no way in without a patch)
- **Number label text**: A short "No.%d" text (a number label) next to the ASSERT and ending debug texts, probably shared by them. Nothing uses it that has been found. (left in the code; no way in without a patch)

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. Possible cause of the difference: interrupt timing. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **Code analysis:** our Ghidra analysis of this ROM currently identifies 1,242 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `0006` (held, 1 byte), `0007` (held, 1 byte), `0008` (held, 1 byte), `0009` (held, 1 byte), `17a96` (held, 1 byte), `17a97` (held, 1 byte), `17a98` (held, 1 byte), `17a99` (held, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4.
- **ROM:** 1 MB (4 Mbit), Bandai 2001 mapper; SHA-1 `3e7492478059d142a6a41b40219eba0c688a8e3f`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games) [3](https://de.wikipedia.org/wiki/Liste_der_WonderSwan-Spiele).

<details><summary>Text found in the ROM (4 strings: debug messages 3, title and build text 1)</summary>

| ROM offset | Text |
|---|---|
| 0xc3898 | WONDER SWAN |
| 0xc3fc4 | ASSERT! NO.%d |
| 0xc493a | ending debug |
| 0xc4f94 | No.%d |

</details>
