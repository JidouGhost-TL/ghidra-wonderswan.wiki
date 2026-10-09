# Super Robot Taisen Compact 2 Dai-1-bu: Chijou Gekidou Hen

**Japanese title:** スーパーロボット大戦COMPACT2 第1部:地上激動編（すーぱーろぼっとたいせん こんぱくと つー だいいちぶ ちじょうげきどうへん）

<a href="images/super-robot-taisen-compact-2-dai-1-bu-chijou-gekidou-hen/title-menus/f000182.png"><img src="images/super-robot-taisen-compact-2-dai-1-bu-chijou-gekidou-hen/title-menus/f000182.png" width="224" alt="Super Robot Taisen Compact 2 Dai-1-bu: Chijou Gekidou Hen screenshot"></a>

**Super Robot Taisen Compact 2 Dai-1-bu: Chijou Gekidou Hen** (Japanese: スーパーロボット大戦COMPACT2 第1部:地上激動編) is a WonderSwan game. **Release:** Japan: 30 March 2000. It was developed by TOSE and published by Banpresto. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `e6911e5bb0a742ba299e05b20ee81f2faa4854a5`).

**What's documented here:** a map of the save data; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Save data](#save-data) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/super-robot-taisen-compact-2-dai-1-bu-chijou-gekidou-hen/opening/f004518.png"><img src="images/super-robot-taisen-compact-2-dai-1-bu-chijou-gekidou-hen/opening/f004518.png" width="224" alt="Super Robot Taisen Compact 2 Dai-1-bu: Chijou Gekidou Hen screenshot"></a> <a href="images/super-robot-taisen-compact-2-dai-1-bu-chijou-gekidou-hen/title-menus/f000182.png"><img src="images/super-robot-taisen-compact-2-dai-1-bu-chijou-gekidou-hen/title-menus/f000182.png" width="224" alt="Super Robot Taisen Compact 2 Dai-1-bu: Chijou Gekidou Hen screenshot"></a> <a href="images/super-robot-taisen-compact-2-dai-1-bu-chijou-gekidou-hen/title-menus/f000722.png"><img src="images/super-robot-taisen-compact-2-dai-1-bu-chijou-gekidou-hen/title-menus/f000722.png" width="224" alt="Super Robot Taisen Compact 2 Dai-1-bu: Chijou Gekidou Hen screenshot"></a> <a href="images/super-robot-taisen-compact-2-dai-1-bu-chijou-gekidou-hen/title-menus/f001088.png"><img src="images/super-robot-taisen-compact-2-dai-1-bu-chijou-gekidou-hen/title-menus/f001088.png" width="224" alt="Super Robot Taisen Compact 2 Dai-1-bu: Chijou Gekidou Hen screenshot"></a> <a href="images/super-robot-taisen-compact-2-dai-1-bu-chijou-gekidou-hen/title-menus/f001200.png"><img src="images/super-robot-taisen-compact-2-dai-1-bu-chijou-gekidou-hen/title-menus/f001200.png" width="224" alt="Super Robot Taisen Compact 2 Dai-1-bu: Chijou Gekidou Hen screenshot"></a> <a href="images/super-robot-taisen-compact-2-dai-1-bu-chijou-gekidou-hen/title-menus/f001328.png"><img src="images/super-robot-taisen-compact-2-dai-1-bu-chijou-gekidou-hen/title-menus/f001328.png" width="224" alt="Super Robot Taisen Compact 2 Dai-1-bu: Chijou Gekidou Hen screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 12 pictures: [screenshot gallery](Super-Robot-Taisen-Compact-2-Dai-1-bu-Chijou-Gekidou-Hen-Screenshots).

## Save data


**Checksum:** It is a 16-bit sum of little-endian words with the carry dropped, processed in 16-byte strides by code at d000:af68: the battle save covers 404E-5F1D and is stored at 5F22, data slots cover their first 0xED0 bytes, and the whole area 404E-7D7D is stored at both 404C and 7D86. The data-slot sums are known from code only, since those slots have never been seen filled. Verified by recomputing it over real saves made by playing.

**What the save holds:** 67 fields are mapped, including work memory, signature, area checksum, battle save: money, battle save: total turns, battle save: owner name, battle save: owner birth year, battle save: owner birth month, battle save: owner birth day, battle save: owner sex, battle save: owner blood type, battle save: marker, battle save: checksum, signature copy and more.

**How to save and load:**

- During a battle, press A on an empty map square to open the map menu, choose セーブ, then はい. This saves the battle exactly where you are (one battle save; a new save replaces it).
- To resume, choose コンティニュー on the title menu; it only appears when a battle save exists.
- The game also has two data slots (Data 1 / Data 2) for saving between maps; they were not tested here.
- Owner name and birthday shown in the game come from the console's owner profile.

**Save file made by playing** (a real save, made the normal way and checked by switching the game off and on): [cartridge SRAM (32,768 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/saves/super-robot-taisen-compact-2-dai-1-bu-chijou-gekidou-hen/super-robot-taisen-compact-2-dai-1-bu-chijou-gekidou-hen.sram). Load it as the game's save memory in your emulator or flash cart; it is a raw copy, the same size as the chip.

**Detailed map of the saved fields traced so far: [Super Robot Taisen Compact 2 Dai-1-bu: Chijou Gekidou Hen save map](Super-Robot-Taisen-Compact-2-Dai-1-bu-Chijou-Gekidou-Hen-Save-map)**

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START). Its code checks X1, X2, X3, X4, A, B, START individually; Y1, Y2, Y3, Y4 are read but no individual check for them was found.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. Possible cause of the difference: timing. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Save (EEPROM): SDK save library (early 1999 build) (writes a word to the WonderSwan's built-in EEPROM).
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick)); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (2)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x3f1612 |
| ws_eeprom_write_word_internal | 0x3da11b |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 229 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `013b` (held, 2 bytes), `013d` (just pressed, 2 bytes), `013f` (held, 2 bytes); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 4 MB (32 Mbit), Bandai 2001 mapper; SHA-1 `e6911e5bb0a742ba299e05b20ee81f2faa4854a5`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/%E3%83%AF%E3%83%B3%E3%83%80%E3%83%BC%E3%82%B9%E3%83%AF%E3%83%B3%E3%81%AE%E3%82%B2%E3%83%BC%E3%83%A0%E3%82%BF%E3%82%A4%E3%83%88%E3%83%AB%E4%B8%80%E8%A6%A7) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games).
