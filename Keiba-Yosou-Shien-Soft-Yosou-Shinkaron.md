# Keiba Yosou Shien Soft: Yosou Shinkaron

**Japanese title:** 競馬予想支援ソフト 予想進化論（けいばよそうしえんそふと よそうしんかろん）

<a href="images/keiba-yosou-shien-soft-yosou-shinkaron/title-menus/f000640.png"><img src="images/keiba-yosou-shien-soft-yosou-shinkaron/title-menus/f000640.png" width="224" alt="Keiba Yosou Shien Soft: Yosou Shinkaron screenshot"></a>

**Keiba Yosou Shien Soft: Yosou Shinkaron** (Japanese: 競馬予想支援ソフト 予想進化論) is a WonderSwan game. **Release:** Japan: 14 September 1999. It was probably developed by Bec and published by Media Entertainment. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `12d26522665cb8ecb3178bc242d984deae438e5c`).

**What's documented here:** a map of the save data; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Save data](#save-data) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/keiba-yosou-shien-soft-yosou-shinkaron/opening/f000112.png"><img src="images/keiba-yosou-shien-soft-yosou-shinkaron/opening/f000112.png" width="224" alt="Keiba Yosou Shien Soft: Yosou Shinkaron screenshot"></a> <a href="images/keiba-yosou-shien-soft-yosou-shinkaron/opening/f000352.png"><img src="images/keiba-yosou-shien-soft-yosou-shinkaron/opening/f000352.png" width="224" alt="Keiba Yosou Shien Soft: Yosou Shinkaron screenshot"></a> <a href="images/keiba-yosou-shien-soft-yosou-shinkaron/title-menus/f000640.png"><img src="images/keiba-yosou-shien-soft-yosou-shinkaron/title-menus/f000640.png" width="224" alt="Keiba Yosou Shien Soft: Yosou Shinkaron screenshot"></a> <a href="images/keiba-yosou-shien-soft-yosou-shinkaron/title-menus/f001254.png"><img src="images/keiba-yosou-shien-soft-yosou-shinkaron/title-menus/f001254.png" width="224" alt="Keiba Yosou Shien Soft: Yosou Shinkaron screenshot"></a> <a href="images/keiba-yosou-shien-soft-yosou-shinkaron/title-menus/f003748.png"><img src="images/keiba-yosou-shien-soft-yosou-shinkaron/title-menus/f003748.png" width="224" alt="Keiba Yosou Shien Soft: Yosou Shinkaron screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 13 pictures: [screenshot gallery](Keiba-Yosou-Shien-Soft-Yosou-Shinkaron-Screenshots).

## Save data

The game's save code uses battery-backed SRAM on the cartridge.

Save blocks seen being loaded or saved (where they sit in save memory, and the [RAM address](Glossary#addresses-c0002837-0x0500-0x32078a) they are copied to):

- SRAM 0x40-0xe7 (168 bytes) <-> RAM 0x1a00
- SRAM 0xe8-0x18f (168 bytes) <-> RAM 0x1a00
- SRAM 0x2998-0x2d00 (873 bytes) <-> RAM 0x1a00
- SRAM 0x2d01-0x3069 (873 bytes) <-> RAM 0x1a00

Each block is protected by a [checksum](Glossary#checksum-in-a-save): a 16-bit sum of 0x5ffe bytes, stored right after them.

Save code (segment:offset): writes `8000:6f79`, `8000:730b`, `8000:853c`; reads `8000:0184`, `8000:0231`, `8000:6f99`, `8000:73dc`, `8000:850b`, `8000:85d3`, `8000:95d0`, `8000:bb03`.

**What the save holds:** 35 fields are mapped, including rec_1a, rec_gap1a, rec_1a0c, rec_gap1a0f, rec_1b, rec_1b5a, rec_1b5b, rec_1b5c, rec_1b5d, rec_1b5e, rec_1b5f, rec_gap1b.

**Detailed map of the saved fields traced so far: [Keiba Yosou Shien Soft: Yosou Shinkaron save map](Keiba-Yosou-Shien-Soft-Yosou-Shinkaron-Save-map)**

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. Both emulators ran the same code in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **Code analysis:** our Ghidra analysis of this ROM currently identifies 251 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `011c` (held, 2 bytes), `011e` (just pressed, 2 bytes), `0120` (auto-repeat, 2 bytes), `0122` (held, 2 bytes); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 1 MB (4 Mbit), Bandai 2001 mapper; SHA-1 `12d26522665cb8ecb3178bc242d984deae438e5c`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games).
