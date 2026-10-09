# Time Bokan Series: Bokan Densetsu: Buta mo Odaterya Doronboo

**Japanese title:** ボカン伝説 ブタもおだてりゃドロンボー（ぼかんでんせつ ぶたもおだてりゃどろんぼー）

<a href="images/time-bokan-series-bokan-densetsu-buta-mo-odaterya-doronboo/title-menus/f000282.png"><img src="images/time-bokan-series-bokan-densetsu-buta-mo-odaterya-doronboo/title-menus/f000282.png" width="224" alt="Time Bokan Series: Bokan Densetsu: Buta mo Odaterya Doronboo screenshot"></a>

**Time Bokan Series: Bokan Densetsu: Buta mo Odaterya Doronboo** (Japanese: ボカン伝説 ブタもおだてりゃドロンボー) is a WonderSwan game. **Release:** Japan: 27 April 2000. It was probably developed by Alpha Unit and published by Banpresto. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `ad77d2e8429d5ed926d514d926050086f4edbeee`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/time-bokan-series-bokan-densetsu-buta-mo-odaterya-doronboo/opening/f000078.png"><img src="images/time-bokan-series-bokan-densetsu-buta-mo-odaterya-doronboo/opening/f000078.png" width="224" alt="Time Bokan Series: Bokan Densetsu: Buta mo Odaterya Doronboo screenshot"></a> <a href="images/time-bokan-series-bokan-densetsu-buta-mo-odaterya-doronboo/opening/f000258.png"><img src="images/time-bokan-series-bokan-densetsu-buta-mo-odaterya-doronboo/opening/f000258.png" width="224" alt="Time Bokan Series: Bokan Densetsu: Buta mo Odaterya Doronboo screenshot"></a> <a href="images/time-bokan-series-bokan-densetsu-buta-mo-odaterya-doronboo/opening/f000370.png"><img src="images/time-bokan-series-bokan-densetsu-buta-mo-odaterya-doronboo/opening/f000370.png" width="224" alt="Time Bokan Series: Bokan Densetsu: Buta mo Odaterya Doronboo screenshot"></a> <a href="images/time-bokan-series-bokan-densetsu-buta-mo-odaterya-doronboo/title-menus/f000200.png"><img src="images/time-bokan-series-bokan-densetsu-buta-mo-odaterya-doronboo/title-menus/f000200.png" width="224" alt="Time Bokan Series: Bokan Densetsu: Buta mo Odaterya Doronboo screenshot"></a> <a href="images/time-bokan-series-bokan-densetsu-buta-mo-odaterya-doronboo/title-menus/f000282.png"><img src="images/time-bokan-series-bokan-densetsu-buta-mo-odaterya-doronboo/title-menus/f000282.png" width="224" alt="Time Bokan Series: Bokan Densetsu: Buta mo Odaterya Doronboo screenshot"></a> <a href="images/time-bokan-series-bokan-densetsu-buta-mo-odaterya-doronboo/title-menus/f000702.png"><img src="images/time-bokan-series-bokan-densetsu-buta-mo-odaterya-doronboo/title-menus/f000702.png" width="224" alt="Time Bokan Series: Bokan Densetsu: Buta mo Odaterya Doronboo screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 12 pictures: [screenshot gallery](Time-Bokan-Series-Bokan-Densetsu-Buta-mo-Odaterya-Doronboo-Screenshots).

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. Both emulators ran the same code in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **Code analysis:** our Ghidra analysis of this ROM currently identifies 1 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `0040` (held, 2 bytes), `0042` (just pressed, 2 bytes); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 1 MB (8 Mbit), Bandai 2001 mapper; SHA-1 `ad77d2e8429d5ed926d514d926050086f4edbeee`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/%E3%83%AF%E3%83%B3%E3%83%80%E3%83%BC%E3%82%B9%E3%83%AF%E3%83%B3%E3%81%AE%E3%82%B2%E3%83%BC%E3%83%A0%E3%82%BF%E3%82%A4%E3%83%88%E3%83%AB%E4%B8%80%E8%A6%A7) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games).
