# Sangokushi for WonderSwan

**Japanese title:** 三國志 for ワンダースワン（さんごくし ふぉー わんだーすわん）

<a href="images/sangokushi-for-wonderswan/title-menus/f000178.png"><img src="images/sangokushi-for-wonderswan/title-menus/f000178.png" width="224" alt="Sangokushi for WonderSwan screenshot"></a>

**Sangokushi for WonderSwan** (Japanese: 三國志 for ワンダースワン) is a WonderSwan game. **Release:** Japan: 1 April 1999. It was developed and published by Koei. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `d064b94f31b15564c9a3dbd3a68690244ea043ac`).

**What's documented here:** a map of the save data; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Save data](#save-data) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/sangokushi-for-wonderswan/opening/f000072.png"><img src="images/sangokushi-for-wonderswan/opening/f000072.png" width="224" alt="Sangokushi for WonderSwan screenshot"></a> <a href="images/sangokushi-for-wonderswan/opening/f000734.png"><img src="images/sangokushi-for-wonderswan/opening/f000734.png" width="224" alt="Sangokushi for WonderSwan screenshot"></a> <a href="images/sangokushi-for-wonderswan/opening/f000914.png"><img src="images/sangokushi-for-wonderswan/opening/f000914.png" width="224" alt="Sangokushi for WonderSwan screenshot"></a> <a href="images/sangokushi-for-wonderswan/opening/f001460.png"><img src="images/sangokushi-for-wonderswan/opening/f001460.png" width="224" alt="Sangokushi for WonderSwan screenshot"></a> <a href="images/sangokushi-for-wonderswan/opening/f001640.png"><img src="images/sangokushi-for-wonderswan/opening/f001640.png" width="224" alt="Sangokushi for WonderSwan screenshot"></a> <a href="images/sangokushi-for-wonderswan/opening/f002058.png"><img src="images/sangokushi-for-wonderswan/opening/f002058.png" width="224" alt="Sangokushi for WonderSwan screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 12 pictures: [screenshot gallery](Sangokushi-for-WonderSwan-Screenshots).

## Save data


Save blocks seen being loaded or saved (where they sit in save memory, and the [RAM address](Glossary#addresses-c0002837-0x0500-0x32078a) they are copied to):

- SRAM 0x2120-0x2127 (8 bytes) <-> RAM 0x111c8

**Checksum:** None. The header check at 9545:000e only compares an 8-byte header ("KOEI", a 16-bit value of 4, an 8-bit value of 2, an 8-bit value of 0x10); the loader at 9545:016b copies the slot back with no other check, and no stored value depends on which slot is used.

**What the save holds:** 67 fields are mapped, including work area, slot, magic, maker code, game code, format code, provinces, gold, food, soldiers, land, flood control, people loyalty, population and more.

**How to save and load:**

- Press START on the main command screen, choose セーブ (Save), then pick slot 1, 2 or 3 and press A; the game shows "セーブがおわりました" when done.
- The same START menu has ロード (Load) to go back to a saved game, and 速度 (Speed), which is also stored in the save.
- To continue after switching on: go past the title screen (1 PLAY or 2 PLAY); the game lists the three slots with each used slot's in-game year and month (dashes = empty slot).
- Saves are kept on the cartridge's battery-backed memory; there are three independent slots and no automatic save.

**Save file made by playing** (a real save, made the normal way and checked by switching the game off and on): [cartridge SRAM (32,768 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/saves/sangokushi-for-wonderswan/sangokushi-for-wonderswan.sram). Load it as the game's save memory in your emulator or flash cart; it is a raw copy, the same size as the chip.

**Detailed map of the saved fields traced so far: [Sangokushi for WonderSwan save map](Sangokushi-for-WonderSwan-Save-map)**

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. Possible cause of the difference: a hardware detail our emulator does not model yet. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **Code analysis:** our Ghidra analysis of this ROM currently identifies 1,375 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **ROM:** 512 KB (4 Mbit), Bandai 2001 mapper; SHA-1 `d064b94f31b15564c9a3dbd3a68690244ea043ac`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games) [3](https://de.wikipedia.org/wiki/Liste_der_WonderSwan-Spiele).
