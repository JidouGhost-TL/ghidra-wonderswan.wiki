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

- SRAM 0x4-0x4 (1 bytes) <-> RAM 0x012d

**Checksum:** A 16-bit sum of bytes 0x0000-0x5FFD is stored little-endian at 0x5FFE, written by code at 8000:02b3 and checked at boot by 8000:0265. Verified by recomputing it over real saves made by playing.

Save code (segment:offset): writes `8000:02b3`, `8000:853c`, `8000:6f79`, `8000:ae05`, `8000:8c41`, `8000:8c74`; reads `8000:0231`, `8000:0184`, `8000:850b`, `8000:6f99`, `8000:87c1`.

**What the save holds:** 34 fields are mapped, including magic, active logic slot, logic1 name, logic1 used, logic1 rules, race number, race day, race month, distance, venue, runners, checksum, work area, not used.

**How to save and load:**

- This program saves by itself: race cards and prediction logic are written to the cartridge memory as soon as you change them; there is no save menu.
- At the very first start (or if the saved data is damaged) it shows a welcome message and fills the memory with 9 sample races and the sample logic "SAMPLE-1".
- Up to 14 race cards and 3 prediction-logic slots are kept; the logic menu chooses which slot is active, and that choice is saved too.
- Loading is automatic: switch the system on and the stored race list appears.

**Save file made by playing** (a real save, made the normal way and checked by switching the game off and on): [cartridge SRAM (32,768 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/saves/keiba-yosou-shien-soft-yosou-shinkaron/keiba-yosou-shien-soft-yosou-shinkaron.sram). Load it as the game's save memory in your emulator or flash cart; it is a raw copy, the same size as the chip.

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
