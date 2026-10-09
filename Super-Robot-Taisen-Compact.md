# Super Robot Taisen Compact

**Japanese title:** スーパーロボット大戦COMPACT（すーぱーろぼっとたいせん こんぱくと）

<a href="images/super-robot-taisen-compact/title-menus/f000182.png"><img src="images/super-robot-taisen-compact/title-menus/f000182.png" width="224" alt="Super Robot Taisen Compact screenshot"></a>

**Super Robot Taisen Compact** (Japanese: スーパーロボット大戦COMPACT) is a WonderSwan game. **Release:** Japan: 28 April 1999. It was developed by TOSE and published by Banpresto. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan, revision 2 ([retail ROM](Glossary#retail-rom) SHA-1 `e93d58ab5819992e54223f5d1c4d5aeb6983d6a3`).

**What's documented here:** a map of the save data; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Save data](#save-data) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/super-robot-taisen-compact/title-menus/f000182.png"><img src="images/super-robot-taisen-compact/title-menus/f000182.png" width="224" alt="Super Robot Taisen Compact screenshot"></a> <a href="images/super-robot-taisen-compact/opening/f001082.png"><img src="images/super-robot-taisen-compact/opening/f001082.png" width="224" alt="Super Robot Taisen Compact screenshot"></a> <a href="images/super-robot-taisen-compact/title-menus/f000542.png"><img src="images/super-robot-taisen-compact/title-menus/f000542.png" width="224" alt="Super Robot Taisen Compact screenshot"></a> <a href="images/super-robot-taisen-compact/title-menus/f001262.png"><img src="images/super-robot-taisen-compact/title-menus/f001262.png" width="224" alt="Super Robot Taisen Compact screenshot"></a> <a href="images/super-robot-taisen-compact/title-menus/f001450.png"><img src="images/super-robot-taisen-compact/title-menus/f001450.png" width="224" alt="Super Robot Taisen Compact screenshot"></a> <a href="images/super-robot-taisen-compact/title-menus/f001604.png"><img src="images/super-robot-taisen-compact/title-menus/f001604.png" width="224" alt="Super Robot Taisen Compact screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 13 pictures: [screenshot gallery](Super-Robot-Taisen-Compact-Screenshots).

## Save data


Save blocks seen being loaded or saved (where they sit in save memory, and the [RAM address](Glossary#addresses-c0002837-0x0500-0x32078a) they are copied to):

- SRAM 0x3ccd-0x3cd0 (4 bytes) <-> RAM 0x0244

**Checksum:** It is a 16-bit sum of little-endian words in 16-byte blocks, computed at d000:a0ce, with the loop skipping the tail of each range. The global sum covers 0x3CCD-0x7FDC and is stored at 0x3CCB with a copy at 0x7FE9; slot 0's sum covers 0x3CCD-0x595C and is stored at 0x5969; and slots 1-3 each sum their first 0xCC0 bytes. Verified by recomputing it over real saves made by playing.

Save code (segment:offset): writes `d000:9658`, `d000:98a8`; reads `d000:9b0c`, `d000:9d6c`.

**What the save holds:** 39 fields are mapped, including live work area, format mark, global checksum, owner birth year, owner birth month, owner birth day, owner sex, owner blood type, map units, valid, checksum, data, format mark copy, global checksum copy and more.

**How to save and load:**

- During a battle map, open the map menu and choose セーブ, then はい: this keeps one mid-battle save.
- On the title screen, コンティニュー resumes that mid-battle save on the map where you saved it.
- The game also keeps three save files for between maps; ロード on the title screen loads one of them. スタート begins a new game.
- If the save area is found damaged at power-on, the game wipes all saves.

**Save file made by playing** (a real save, made the normal way and checked by switching the game off and on): [cartridge SRAM (32,768 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/saves/super-robot-taisen-compact/super-robot-taisen-compact.sram). Load it as the game's save memory in your emulator or flash cart; it is a raw copy, the same size as the chip.

**Detailed map of the saved fields traced so far: [Super Robot Taisen Compact save map](Super-Robot-Taisen-Compact-Save-map)**

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START). Its code checks X1, X2, X3, X4, A, B, START individually; Y1, Y2, Y3, Y4 are read but no individual check for them was found.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. Possible cause of the difference: timing. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (2)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x1f150a |
| sdk_sound_update_channel_mask | 0x1f14de |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 94 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `013b` (held, 2 bytes), `013d` (just pressed, 2 bytes), `013f` (held, 2 bytes), `0262` (held, 1 byte), `0263` (held, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 2 MB (16 Mbit), Bandai 2001 mapper; SHA-1 `e93d58ab5819992e54223f5d1c4d5aeb6983d6a3`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/%E3%83%AF%E3%83%B3%E3%83%80%E3%83%BC%E3%82%B9%E3%83%AF%E3%83%B3%E3%81%AE%E3%82%B2%E3%83%BC%E3%83%A0%E3%82%BF%E3%82%A4%E3%83%88%E3%83%AB%E4%B8%80%E8%A6%A7) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games) [3](https://www.mobygames.com/game/98527/super-robot-taisen-compact/releases/wonderswan/).
