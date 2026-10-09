# Digital Monster Ver. WonderSwan

**Japanese title:** デジタルモンスター Ver. ワンダースワン（でじたるもんすたー ばーじょん わんだーすわん）

<a href="images/digital-monster-ver-wonderswan/title-menus/f000182.png"><img src="images/digital-monster-ver-wonderswan/title-menus/f000182.png" width="224" alt="Digital Monster Ver. WonderSwan screenshot"></a>

**Digital Monster Ver. WonderSwan** (Japanese: デジタルモンスター Ver. ワンダースワン) is a WonderSwan game. **Release:** Japan: 25 March 1999. It was probably developed by SIMS and published by Bandai. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan, revision 1 ([retail ROM](Glossary#retail-rom) SHA-1 `ecea24db6e65254ab4d6e312de0eb951c7df716f`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/digital-monster-ver-wonderswan/opening/f000542.png"><img src="images/digital-monster-ver-wonderswan/opening/f000542.png" width="224" alt="Digital Monster Ver. WonderSwan screenshot"></a> <a href="images/digital-monster-ver-wonderswan/opening/f000614.png"><img src="images/digital-monster-ver-wonderswan/opening/f000614.png" width="224" alt="Digital Monster Ver. WonderSwan screenshot"></a> <a href="images/digital-monster-ver-wonderswan/opening/f000794.png"><img src="images/digital-monster-ver-wonderswan/opening/f000794.png" width="224" alt="Digital Monster Ver. WonderSwan screenshot"></a> <a href="images/digital-monster-ver-wonderswan/title-menus/f000182.png"><img src="images/digital-monster-ver-wonderswan/title-menus/f000182.png" width="224" alt="Digital Monster Ver. WonderSwan screenshot"></a> <a href="images/digital-monster-ver-wonderswan/title-menus/f000602.png"><img src="images/digital-monster-ver-wonderswan/title-menus/f000602.png" width="224" alt="Digital Monster Ver. WonderSwan screenshot"></a> <a href="images/digital-monster-ver-wonderswan/title-menus/f000782.png"><img src="images/digital-monster-ver-wonderswan/title-menus/f000782.png" width="224" alt="Digital Monster Ver. WonderSwan screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 10 pictures: [screenshot gallery](Digital-Monster-Ver-WonderSwan-Screenshots).

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. Both emulators ran the same code in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **Code analysis:** our Ghidra analysis of this ROM currently identifies 435 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `0600` (held, 2 bytes), `0604` (held, 1 byte), `0605` (held, 1 byte), `0606` (changed, 1 byte), `0607` (changed, 1 byte), `0608` (held|changed, 1 byte), `0609` (held|changed, 1 byte), `0b4c` (changed, 1 byte), `0b4d` (changed, 1 byte), `0b4e` (held, 1 byte), `0b4f` (held, 1 byte), `0b50` (held|changed, 1 byte), `0b51` (held|changed, 1 byte), `10b4c` (changed, 1 byte), `10b4d` (changed, 1 byte), `10b4e` (held, 1 byte), `10b4f` (held, 1 byte), `10b50` (held|changed, 1 byte), `10b51` (held|changed, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 2 MB (16 Mbit), Bandai 2001 mapper; SHA-1 `ecea24db6e65254ab4d6e312de0eb951c7df716f`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games).

<details><summary>Text found in the ROM (38 strings: staff credits 36, version 2)</summary>

| ROM offset | Text |
|---|---|
| 0x1ba0cc | VERSION |
| 0x1ba328 | M.ASANO |
| 0x1ba334 | A.YOKOI |
| 0x1ba33f | T.HIGUCHI |
| 0x1ba34c | Y.TAKENAKA |
| 0x1ba35c | M.AKINE |
| 0x1ba368 | T.TAKEI |
| 0x1ba374 | M.KANNO |
| 0x1ba37f | N.TAKESHI |
| 0x1ba38c | T.YAMANAKA |
| 0x1ba39c | H.MAEDA |
| 0x1ba3a7 | K.NOZAWA |
| 0x1ba3b4 | D.ITOU |
| 0x1ba3bf | Y.YOSHINO |
| 0x1ba3cd | N.TANABE |
| 0x1ba3da | M.IIDA |
| 0x1ba3e5 | N.MACHIDA |
| 0x1ba3f2 | H.KATAGIRI |
| 0x1ba400 | H.YAMAGUCHI |
| 0x1ba40f | H.FUKUOKA |
| 0x1ba41a | PRODUCER |
| 0x1ba424 | SPECIAL THANKS |
| 0x1ba434 | CHARACTER DESIGN |
| 0x1ba446 | GAME DESIGN |
| 0x1ba452 | PLANNING |
| 0x1ba45c | PLANNING ADVISER |
| 0x1ba46e | ART WORK DIRECTOR |
| 0x1ba480 | DIRECTOR |
| 0x1ba48a | EXECUTIVE PRODUCER |
| 0x1ba49e | PROGRAM |
| 0x1ba4a6 | DESIGN |
| 0x1ba4ae | SOUND |
| 0x1ba4b4 | PRESENTED BY |
| 0x1ba4c8 | BANDAI |
| 0x1ba4d0 | DIGITAL MONSTER |
| 0x1ba4e0 | VER.WONDER SWAN |
| 0x1ba4f5 | STAFF |
| 0x1ba510 | PLAYING |

</details>
