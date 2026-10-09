# Kakutou Ryouri Densetsu Bistro Recipe: Wonder Battle Hen

**Japanese title:** 格闘料理伝説ビストロレシピ 〜ワンダーバトル編〜（かくとうりょうりでんせつ びすとろれしぴ わんだーばとるへん）

<a href="images/kakutou-ryouri-densetsu-bistro-recipe-wonder-battle-hen/title-menus/f000616.png"><img src="images/kakutou-ryouri-densetsu-bistro-recipe-wonder-battle-hen/title-menus/f000616.png" width="224" alt="Kakutou Ryouri Densetsu Bistro Recipe: Wonder Battle Hen screenshot"></a>

**Kakutou Ryouri Densetsu Bistro Recipe: Wonder Battle Hen** (Japanese: 格闘料理伝説ビストロレシピ 〜ワンダーバトル編〜) is a WonderSwan game. **Release:** Japan: 30 September 1999. It was probably developed by Red Entertainment and published by Banpresto. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (8 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `b40fbc7b72921c9ac31330831c0f77e4133ec7d6`).

**What's documented here:** sound test that you can open with a patch from this page; a sample save file and the full save format, with C structs and a parser; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Hidden features and debug menus](#hidden-features-and-debug-menus) · [Save data](#save-data) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/kakutou-ryouri-densetsu-bistro-recipe-wonder-battle-hen/opening/f000076.png"><img src="images/kakutou-ryouri-densetsu-bistro-recipe-wonder-battle-hen/opening/f000076.png" width="224" alt="Kakutou Ryouri Densetsu Bistro Recipe: Wonder Battle Hen screenshot"></a> <a href="images/kakutou-ryouri-densetsu-bistro-recipe-wonder-battle-hen/opening/f000354.png"><img src="images/kakutou-ryouri-densetsu-bistro-recipe-wonder-battle-hen/opening/f000354.png" width="224" alt="Kakutou Ryouri Densetsu Bistro Recipe: Wonder Battle Hen screenshot"></a> <a href="images/kakutou-ryouri-densetsu-bistro-recipe-wonder-battle-hen/opening/f001008.png"><img src="images/kakutou-ryouri-densetsu-bistro-recipe-wonder-battle-hen/opening/f001008.png" width="224" alt="Kakutou Ryouri Densetsu Bistro Recipe: Wonder Battle Hen screenshot"></a> <a href="images/kakutou-ryouri-densetsu-bistro-recipe-wonder-battle-hen/title-menus/f000436.png"><img src="images/kakutou-ryouri-densetsu-bistro-recipe-wonder-battle-hen/title-menus/f000436.png" width="224" alt="Kakutou Ryouri Densetsu Bistro Recipe: Wonder Battle Hen screenshot"></a> <a href="images/kakutou-ryouri-densetsu-bistro-recipe-wonder-battle-hen/title-menus/f000616.png"><img src="images/kakutou-ryouri-densetsu-bistro-recipe-wonder-battle-hen/title-menus/f000616.png" width="224" alt="Kakutou Ryouri Densetsu Bistro Recipe: Wonder Battle Hen screenshot"></a> <a href="images/kakutou-ryouri-densetsu-bistro-recipe-wonder-battle-hen/title-menus/f002356.png"><img src="images/kakutou-ryouri-densetsu-bistro-recipe-wonder-battle-hen/title-menus/f002356.png" width="224" alt="Kakutou Ryouri Densetsu Bistro Recipe: Wonder Battle Hen screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 40 pictures: [screenshot gallery](Kakutou-Ryouri-Densetsu-Bistro-Recipe-Wonder-Battle-Hen-Screenshots).

## Hidden features and debug menus

This one needs a small [IPS patch](Glossary#ips-patch) to the game. Before patching, check that your copy is the same retail ROM the patches were made for: [CRC32](Glossary#crc32-and-sha-256) `4d103236`, SHA-256 `d19bd67f6ea253f39921b190ab505790bbbfce9519c67e7850b4834c53ae3ae7`. Then follow [How to apply a patch](How-to-apply-a-patch). Button names are explained in the [glossary](Glossary#buttons-x1-x4-y1-y4-a-b-start).

### Sound test

**Needs a patch:** [download sound-test-boot.ips](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/patches/kakutou-ryouri-densetsu-bistro-recipe-wonder-battle-hen/sound-test-boot.ips) (15 bytes) · Partly tested in an emulator.

**How to get there:** route not recorded yet.

**How to leave:** not recorded; switching the console off always works.

## Save data

**Detailed save map:** [Kakutou Ryouri Densetsu Bistro Recipe: Wonder Battle Hen save map](Kakutou-Ryouri-Densetsu-Bistro-Recipe-Wonder-Battle-Hen-Save-map): every field, where it sits and what it means.

**Save format files:** [save.h](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/kakutou-ryouri-densetsu-bistro-recipe-wonder-battle-hen/save.h) (C structs of the whole save, every field commented) and [parse_save.py](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/kakutou-ryouri-densetsu-bistro-recipe-wonder-battle-hen/parse_save.py) (Python 3, no dependencies: `python3 parse_save.py <save file>` prints every field as JSON and checks the checksums; `--fix <in> <out>` rewrites the checksums after an edit). Licence: MIT OR Apache-2.0.

**Sample save file:** [cartridge SRAM (32,768 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/saves/kakutou-ryouri-densetsu-bistro-recipe-wonder-battle-hen/kakutou-ryouri-densetsu-bistro-recipe-wonder-battle-hen.sram). A real save, made by playing the game the normal way and checked by switching the game off and on. Load it as the game's save memory in your emulator or flash cart; it is a raw copy, the same size as the chip.

**How to save and load:**

- The game has one save file.
- To save: press START on the field to open the menu, choose Save (the last entry), then answer yes to "Save?".
- To load: on the title screen choose Continue. A box shows your name, where you saved, your Foodon count and play time; answer yes to "Load?".
- Saving again replaces the old save.


Save blocks seen being loaded or saved (where they sit in save memory, and the [RAM address](Glossary#addresses-c0002837-0x0500-0x32078a) they are copied to):

- SRAM 0x0-0x7ff (2,048 bytes) <-> RAM 0x10800

**Checksum:** The 2 KB slot is protected by a 16-bit sum of its 1023 little-endian words (offsets 0x000-0x7FD), stored at 0x7FE, plus a format mark: 137 words counting 0..0x88 at 0x6EC. Both are written by the save routine (4000:07C6) and both must match for the loader (4000:076F) to accept the save; blank memory passes the sum but fails the mark, so a fresh cartridge offers no Continue option.

**What the save holds:** 42 fields are mapped, including save slot, playtime ticks, playtime seconds, playtime minutes, playtime hours, map, player x, player y, player name, items, blank cards, foodon count, money, foodon party and more.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. Both emulators ran the same code in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **Code analysis:** our Ghidra analysis of this ROM currently identifies 382 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **ROM:** 1 MB (8 Mbit), Bandai 2001 mapper; SHA-1 `b40fbc7b72921c9ac31330831c0f77e4133ec7d6`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games) [3](https://ja.wikipedia.org/wiki/格闘料理伝説ビストロレシピ).
