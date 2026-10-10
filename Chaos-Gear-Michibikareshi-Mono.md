# Chaos Gear: Michibikareshi Mono

**Japanese title:** カオスギア 〜導かれし者〜（かおすぎあ みちびかれしもの）

<a href="images/chaos-gear-michibikareshi-mono/title-menus/f000182.png"><img src="images/chaos-gear-michibikareshi-mono/title-menus/f000182.png" width="224" alt="Chaos Gear: Michibikareshi Mono screenshot"></a>

**Chaos Gear: Michibikareshi Mono** (Japanese: カオスギア 〜導かれし者〜) is a WonderSwan game. **Release:** Japan: 10 June 1999. It was developed by Lay-Up and published by Bandai. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `e212bba4fac51bbfcf440966da0e67b1686dcfc5`).

**What's documented here:** a sample save file and the full save format, with C structs and a parser; developer leftovers found in the code; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Hidden features and debug menus](#hidden-features-and-debug-menus) · [Save data](#save-data) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/chaos-gear-michibikareshi-mono/opening/f001314.png"><img src="images/chaos-gear-michibikareshi-mono/opening/f001314.png" width="224" alt="Chaos Gear: Michibikareshi Mono screenshot"></a> <a href="images/chaos-gear-michibikareshi-mono/opening/f001922.png"><img src="images/chaos-gear-michibikareshi-mono/opening/f001922.png" width="224" alt="Chaos Gear: Michibikareshi Mono screenshot"></a> <a href="images/chaos-gear-michibikareshi-mono/opening/f002282.png"><img src="images/chaos-gear-michibikareshi-mono/opening/f002282.png" width="224" alt="Chaos Gear: Michibikareshi Mono screenshot"></a> <a href="images/chaos-gear-michibikareshi-mono/opening/f003362.png"><img src="images/chaos-gear-michibikareshi-mono/opening/f003362.png" width="224" alt="Chaos Gear: Michibikareshi Mono screenshot"></a> <a href="images/chaos-gear-michibikareshi-mono/opening/f003542.png"><img src="images/chaos-gear-michibikareshi-mono/opening/f003542.png" width="224" alt="Chaos Gear: Michibikareshi Mono screenshot"></a> <a href="images/chaos-gear-michibikareshi-mono/opening/f004802.png"><img src="images/chaos-gear-michibikareshi-mono/opening/f004802.png" width="224" alt="Chaos Gear: Michibikareshi Mono screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 43 pictures: [screenshot gallery](Chaos-Gear-Michibikareshi-Mono-Screenshots).

## Hidden features and debug menus

Developer leftovers found in the game code. None of them can be reached in the game yet, and there is no patch for them.

- **Debug staff credit (not a debug feature)**: Not a debug feature: the ending staff roll has a section headed "＜デバッグ＞" that credits a staff member (松田　直紀), next to sections such as "＜音楽＞" (music) and "＜スペシャルサンクス＞". (works on the unmodified game)

## Save data

**Detailed save map:** [Chaos Gear: Michibikareshi Mono save map](Chaos-Gear-Michibikareshi-Mono-Save-map): every field, where it sits and what it means.

**Save format files:** [save.h](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/chaos-gear-michibikareshi-mono/save.h) (C structs of the whole save, every field commented) and [parse_save.py](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/chaos-gear-michibikareshi-mono/parse_save.py) (Python 3, no dependencies: `python3 parse_save.py <save file>` prints every field as JSON and checks the checksums; `--fix <in> <out>` rewrites the checksums after an edit). Licence: MIT OR Apache-2.0.

**Sample save file:** [cartridge SRAM (32,768 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/saves/chaos-gear-michibikareshi-mono/chaos-gear-michibikareshi-mono.sram). A real save, made by playing the game the normal way and checked by switching the game off and on. Load it as the game's save memory in your emulator or flash cart; it is a raw copy, the same size as the chip.

**How to save and load:**

- Saving is manual. On the campaign field map, press Y3 to bring up the save prompt ("Do you want to save?"), choose yes, and wait for "Saved.".
- There is one save slot; a new save overwrites it.
- To load, choose Continue on the title menu; it only appears once a save exists, and returns you to the field map where you saved.
- If the save is damaged, the game quietly wipes it at power-on and only New Game is offered.


Save blocks seen being loaded or saved (where they sit in save memory, and the [RAM address](Glossary#addresses-c0002837-0x0500-0x32078a) they are copied to):

- SRAM 0x27a5-0x27cc (40 bytes) <-> RAM 0x0444

**Checksum:** Checksum at SRAM 0x2FFE (u16le): 16-bit sum of all little-endian words at 0x0000-0x2FFB, then rotated right by (low byte of the sum) bits (code 5000:314e computes, 5000:316e stores, 5000:3136 verifies at boot after the magic check at 5000:311a). On mismatch the boot code (5000:310c) calls 5000:3180, which silently zeroes 0x0000-0x2FFD, rewrites the magic and a fresh checksum, so the save is lost. Verified by recomputing it over real saves made by playing.

Save code (segment:offset): writes `5000:32fb`; reads `5000:3373`.

**What the save holds:** 93 fields are mapped, including magic, save present, army count, army records, army x, army y, army pos, army member, member present, member unit id, table a, table b, entity x, entity y and more.

## Link play

Two players can trade or exchange with two consoles and a link cable.
Modes: 戦力の交換 via cable; 対戦.
Menu text: ケーブルを使って 相手と戦力の交換ができます; 対戦用の部隊.
**Tested with two consoles:** the two consoles find each other and exchange data, but our test has not yet got into the linked game itself.

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START). Its code checks X1, X2, X3, X4, Y1, Y3, A, B, START individually; Y2, Y4 are read but no individual check for them was found.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. Both emulators ran the same code in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **Code analysis:** our Ghidra analysis of this ROM currently identifies 718 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `038a` (just pressed, 2 bytes), `038c` (held, 2 bytes), `038e` (auto-repeat, 2 bytes), `0390` (auto-repeat, 2 bytes); bit values (hex): 10=Y1, 20=Y2, 40=Y3, 80=Y4, 100=X1, 200=X2, 400=X3, 800=X4, 2000=START, 4000=A, 8000=B.
- **ROM:** 2 MB (16 Mbit), Bandai 2001 mapper; SHA-1 `e212bba4fac51bbfcf440966da0e67b1686dcfc5`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/%E3%83%AF%E3%83%B3%E3%83%80%E3%83%BC%E3%82%B9%E3%83%AF%E3%83%B3%E3%81%AE%E3%82%B2%E3%83%BC%E3%83%A0%E3%82%BF%E3%82%A4%E3%83%88%E3%83%AB%E4%B8%80%E8%A6%A7) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games).

<details><summary>Text found in the ROM (14 strings: staff credits 12, debug messages 1, version 1)</summary>

| ROM offset | Text |
|---|---|
| 0x1530fc | CHAOS GEAR V1.00 |
| 0x16d7d0 | ＜プロデューサー＞ |
| 0x16d818 | ＜企画＞ |
| 0x16d890 | ＜プログラム＞ |
| 0x16d8d8 | ＜グラフィック＞ |
| 0x16d8f0 | 　ふじた　ゆういちろう |
| 0x16d980 | 　つるとめ　ゆか |
| 0x16d9b0 | ＜音楽＞ |
| 0x16d9f8 | ＜設定・監修＞ |
| 0x16da10 | 　中井　まれかつ |
| 0x16da28 | 　やまもと　けん |
| 0x16dad0 | ＜デバッグ＞ |
| 0x16db48 | 　スタジオ・スタット　 |
| 0x16db90 | 　株式会社バンダイ |

</details>
