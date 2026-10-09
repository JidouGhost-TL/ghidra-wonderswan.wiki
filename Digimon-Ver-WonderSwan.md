# Digimon Ver. WonderSwan

**Japanese title:** デジタルモンスター Ver. ワンダースワン（でじたるもんすたー ばーじょん わんだーすわん） *(the title of the Japanese release; this page is the Hong Kong, English text version)*

<a href="images/digimon-ver-wonderswan/title-menus/f001142.png"><img src="images/digimon-ver-wonderswan/title-menus/f001142.png" width="224" alt="Digimon Ver. WonderSwan screenshot"></a>

**Digimon Ver. WonderSwan** (Japanese: デジタルモンスター Ver. ワンダースワン) is a WonderSwan game. **Release:** Hong Kong: release date unknown. It was probably developed by SIMS and published by Bandai. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Hong Kong, English text ([retail ROM](Glossary#retail-rom) SHA-1 `5cc59ec1687fe83ec5fb048d3dfc37849747df34`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/digimon-ver-wonderswan/opening/f000542.png"><img src="images/digimon-ver-wonderswan/opening/f000542.png" width="224" alt="Digimon Ver. WonderSwan screenshot"></a> <a href="images/digimon-ver-wonderswan/opening/f000614.png"><img src="images/digimon-ver-wonderswan/opening/f000614.png" width="224" alt="Digimon Ver. WonderSwan screenshot"></a> <a href="images/digimon-ver-wonderswan/opening/f000794.png"><img src="images/digimon-ver-wonderswan/opening/f000794.png" width="224" alt="Digimon Ver. WonderSwan screenshot"></a> <a href="images/digimon-ver-wonderswan/title-menus/f000182.png"><img src="images/digimon-ver-wonderswan/title-menus/f000182.png" width="224" alt="Digimon Ver. WonderSwan screenshot"></a> <a href="images/digimon-ver-wonderswan/title-menus/f000602.png"><img src="images/digimon-ver-wonderswan/title-menus/f000602.png" width="224" alt="Digimon Ver. WonderSwan screenshot"></a> <a href="images/digimon-ver-wonderswan/title-menus/f000782.png"><img src="images/digimon-ver-wonderswan/title-menus/f000782.png" width="224" alt="Digimon Ver. WonderSwan screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 10 pictures: [screenshot gallery](Digimon-Ver-WonderSwan-Screenshots).

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. Both emulators ran the same code in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **Code analysis:** our Ghidra analysis of this ROM currently identifies 442 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `0600` (held, 2 bytes), `0604` (held, 1 byte), `0605` (held, 1 byte), `0606` (changed, 1 byte), `0607` (changed, 1 byte), `0608` (held|changed, 1 byte), `0609` (held|changed, 1 byte), `0b4c` (changed, 1 byte), `0b4d` (changed, 1 byte), `0b4e` (held, 1 byte), `0b4f` (held, 1 byte), `0b50` (held|changed, 1 byte), `0b51` (held|changed, 1 byte), `10b4c` (changed, 1 byte), `10b4d` (changed, 1 byte), `10b4e` (held, 1 byte), `10b4f` (held, 1 byte), `10b50` (held|changed, 1 byte), `10b51` (held|changed, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 2 MB (16 Mbit), Bandai 2001 mapper; SHA-1 `5cc59ec1687fe83ec5fb048d3dfc37849747df34`.
- **Sources** for the release date and developer: [1](https://en.wikipedia.org/wiki/List_of_WonderSwan_games) [2](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [3](https://wikimon.net/Digital_Monster_Ver._WonderSwan).

<details><summary>Text found in the ROM (38 strings: staff credits 36, version 2)</summary>

| ROM offset | Text |
|---|---|
| 0x1ba368 | VERSION |
| 0x1baf38 | M.ASANO |
| 0x1baf44 | A.YOKOI |
| 0x1baf4f | T.HIGUCHI |
| 0x1baf5c | Y.TAKENAKA |
| 0x1baf6c | M.AKINE |
| 0x1baf78 | T.TAKEI |
| 0x1baf84 | M.KANNO |
| 0x1baf8f | N.TAKESHI |
| 0x1baf9c | T.YAMANAKA |
| 0x1bafac | H.MAEDA |
| 0x1bafb7 | K.NOZAWA |
| 0x1bafc4 | D.ITOU |
| 0x1bafcf | Y.YOSHINO |
| 0x1bafdd | N.TANABE |
| 0x1bafea | M.IIDA |
| 0x1baff5 | N.MACHIDA |
| 0x1bb002 | H.KATAGIRI |
| 0x1bb010 | H.YAMAGUCHI |
| 0x1bb01f | H.FUKUOKA |
| 0x1bb02a | PRODUCER |
| 0x1bb034 | SPECIAL THANKS |
| 0x1bb044 | CHARACTER DESIGN |
| 0x1bb056 | GAME DESIGN |
| 0x1bb062 | PLANNING |
| 0x1bb06c | PLANNING ADVISER |
| 0x1bb07e | ART WORK DIRECTOR |
| 0x1bb090 | DIRECTOR |
| 0x1bb09a | EXECUTIVE PRODUCER |
| 0x1bb0ae | PROGRAM |
| 0x1bb0b6 | DESIGN |
| 0x1bb0be | SOUND |
| 0x1bb0c4 | PRESENTED BY |
| 0x1bb0d8 | BANDAI |
| 0x1bb0e0 | DIGITAL MONSTER |
| 0x1bb0f0 | VER.WONDER SWAN |
| 0x1bb105 | STAFF |
| 0x1bb120 | PLAYING |

</details>
