# Super Robot Taisen Compact 2 Dai-2-bu: Uchuu Gekishin Hen

**Japanese title:** スーパーロボット大戦COMPACT2 第2部:宇宙激震編（すーぱーろぼっとたいせん こんぱくと つー だいにぶ うちゅうげきしんへん）

<a href="images/super-robot-taisen-compact-2-dai-2-bu-uchuu-gekishin-hen/title-menus/f000182.png"><img src="images/super-robot-taisen-compact-2-dai-2-bu-uchuu-gekishin-hen/title-menus/f000182.png" width="224" alt="Super Robot Taisen Compact 2 Dai-2-bu: Uchuu Gekishin Hen screenshot"></a>

**Super Robot Taisen Compact 2 Dai-2-bu: Uchuu Gekishin Hen** (Japanese: スーパーロボット大戦COMPACT2 第2部:宇宙激震編) is a WonderSwan game. **Release:** Japan: 14 September 2000. It was developed by TOSE and published by Banpresto. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan, revision 4 ([retail ROM](Glossary#retail-rom) SHA-1 `6014ac0b8978e710f26c9cc41180cdf788584743`).

**What's documented here:** a map of the save data; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Save data](#save-data) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/super-robot-taisen-compact-2-dai-2-bu-uchuu-gekishin-hen/opening/f022564.png"><img src="images/super-robot-taisen-compact-2-dai-2-bu-uchuu-gekishin-hen/opening/f022564.png" width="224" alt="Super Robot Taisen Compact 2 Dai-2-bu: Uchuu Gekishin Hen screenshot"></a> <a href="images/super-robot-taisen-compact-2-dai-2-bu-uchuu-gekishin-hen/title-menus/f000182.png"><img src="images/super-robot-taisen-compact-2-dai-2-bu-uchuu-gekishin-hen/title-menus/f000182.png" width="224" alt="Super Robot Taisen Compact 2 Dai-2-bu: Uchuu Gekishin Hen screenshot"></a> <a href="images/super-robot-taisen-compact-2-dai-2-bu-uchuu-gekishin-hen/title-menus/f000722.png"><img src="images/super-robot-taisen-compact-2-dai-2-bu-uchuu-gekishin-hen/title-menus/f000722.png" width="224" alt="Super Robot Taisen Compact 2 Dai-2-bu: Uchuu Gekishin Hen screenshot"></a> <a href="images/super-robot-taisen-compact-2-dai-2-bu-uchuu-gekishin-hen/title-menus/f001088.png"><img src="images/super-robot-taisen-compact-2-dai-2-bu-uchuu-gekishin-hen/title-menus/f001088.png" width="224" alt="Super Robot Taisen Compact 2 Dai-2-bu: Uchuu Gekishin Hen screenshot"></a> <a href="images/super-robot-taisen-compact-2-dai-2-bu-uchuu-gekishin-hen/title-menus/f001202.png"><img src="images/super-robot-taisen-compact-2-dai-2-bu-uchuu-gekishin-hen/title-menus/f001202.png" width="224" alt="Super Robot Taisen Compact 2 Dai-2-bu: Uchuu Gekishin Hen screenshot"></a> <a href="images/super-robot-taisen-compact-2-dai-2-bu-uchuu-gekishin-hen/title-menus/f001330.png"><img src="images/super-robot-taisen-compact-2-dai-2-bu-uchuu-gekishin-hen/title-menus/f001330.png" width="224" alt="Super Robot Taisen Compact 2 Dai-2-bu: Uchuu Gekishin Hen screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 12 pictures: [screenshot gallery](Super-Robot-Taisen-Compact-2-Dai-2-bu-Uchuu-Gekishin-Hen-Screenshots).

## Save data


**Checksum:** It is a 16-bit sum of little-endian words, computed at d000:b0a6: per slot, the battle save covers 33eb-53ba and is stored at 53c0, plus a whole-area sum over 33eb-741a stored twice, at 33e9 and 7426, next to a signature 007b at 33e7/7424. The clear records use a separate word sum at c000:4d5a, known from code only because those records have always been empty. Verified by recomputing it over real saves made by playing.

**What the save holds:** 79 fields are mapped, including work memory, signature, area checksum, suspend: money, suspend: total turns, suspend: owner name, suspend: battle units, suspend: battle objects, suspend: marker, suspend: checksum, signature copy, area checksum copy, console profile.

**How to save and load:**

- During a battle: open the map menu (press A on an empty square), choose セーブ (Save) and answer はい (Yes). This keeps one battle save; resume it with コンティニュー (Continue) on the title menu.
- Between battles the game also has two numbered save slots (Data 1 and Data 2); load them with ロード (Load) on the title menu.
- コンティニュー can only be chosen when a battle save exists; otherwise the cursor skips it.
- When a part of the story is finished, a short clear record is kept for transfer to the next part (データ転送).
- The save is protected by checksums; if the save memory is damaged the game clears all slots at power-on.

**Save file made by playing** (a real save, made the normal way and checked by switching the game off and on): [cartridge SRAM (32,768 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/saves/super-robot-taisen-compact-2-dai-2-bu-uchuu-gekishin-hen/super-robot-taisen-compact-2-dai-2-bu-uchuu-gekishin-hen.sram). Load it as the game's save memory in your emulator or flash cart; it is a raw copy, the same size as the chip.

**Detailed map of the saved fields traced so far: [Super Robot Taisen Compact 2 Dai-2-bu: Uchuu Gekishin Hen save map](Super-Robot-Taisen-Compact-2-Dai-2-bu-Uchuu-Gekishin-Hen-Save-map)**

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
| sdk_sound_volume_slide | 0x3f1642 |
| ws_eeprom_write_word_internal | 0x3da205 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 237 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `013b` (held, 2 bytes), `013d` (just pressed, 2 bytes), `013f` (held, 2 bytes); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 4 MB (32 Mbit), Bandai 2001 mapper; SHA-1 `6014ac0b8978e710f26c9cc41180cdf788584743`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/%E3%83%AF%E3%83%B3%E3%83%80%E3%83%BC%E3%82%B9%E3%83%AF%E3%83%B3%E3%81%AE%E3%82%B2%E3%83%BC%E3%83%A0%E3%82%BF%E3%82%A4%E3%83%88%E3%83%AB%E4%B8%80%E8%A6%A7) [2](https://www.mobygames.com/game/142002/super-robot-taisen-compact-2-dai-2-bu-uchu-gekishin-hen/releases/wonderswan/) [3](https://gamefaqs.gamespot.com/wonderswan/578831-super-robot-taisen-compact-2-dai-2-bu-uchuu-gekishin-hen/data).
