# Pocket no Naka no Doraemon

**Japanese title:** ポケットの中のDoraemon（ぽけっとのなかのどらえもん）

<a href="images/pocket-no-naka-no-doraemon/title-menus/f000466.png"><img src="images/pocket-no-naka-no-doraemon/title-menus/f000466.png" width="224" alt="Pocket no Naka no Doraemon screenshot"></a>

**Pocket no Naka no Doraemon** (Japanese: ポケットの中のDoraemon) is a WonderSwan Color game. **Release:** Japan: 24 May 2001. It was developed and published by Bandai. It saves to [EEPROM](Glossary#eeprom) on the cartridge (2 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `57338999b949589c36ce116a30f433e9618685e4`).

**What's documented here:** a sample save file and the full save format, with C structs and a parser; its online (WonderGate) features; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Save data](#save-data) · [Online features](#online-features) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/pocket-no-naka-no-doraemon/opening/f000572.png"><img src="images/pocket-no-naka-no-doraemon/opening/f000572.png" width="224" alt="Pocket no Naka no Doraemon screenshot"></a> <a href="images/pocket-no-naka-no-doraemon/opening/f000668.png"><img src="images/pocket-no-naka-no-doraemon/opening/f000668.png" width="224" alt="Pocket no Naka no Doraemon screenshot"></a> <a href="images/pocket-no-naka-no-doraemon/opening/f000848.png"><img src="images/pocket-no-naka-no-doraemon/opening/f000848.png" width="224" alt="Pocket no Naka no Doraemon screenshot"></a> <a href="images/pocket-no-naka-no-doraemon/opening/f001214.png"><img src="images/pocket-no-naka-no-doraemon/opening/f001214.png" width="224" alt="Pocket no Naka no Doraemon screenshot"></a> <a href="images/pocket-no-naka-no-doraemon/opening/f001566.png"><img src="images/pocket-no-naka-no-doraemon/opening/f001566.png" width="224" alt="Pocket no Naka no Doraemon screenshot"></a> <a href="images/pocket-no-naka-no-doraemon/opening/f002286.png"><img src="images/pocket-no-naka-no-doraemon/opening/f002286.png" width="224" alt="Pocket no Naka no Doraemon screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 30 pictures: [screenshot gallery](Pocket-no-Naka-no-Doraemon-Screenshots).

## Save data

**Detailed save map:** [Pocket no Naka no Doraemon save map](Pocket-no-Naka-no-Doraemon-Save-map): every field, where it sits and what it means.

**Save format files:** [save.h](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/pocket-no-naka-no-doraemon/save.h) (C structs of the whole save, every field commented) and [parse_save.py](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/pocket-no-naka-no-doraemon/parse_save.py) (Python 3, no dependencies: `python3 parse_save.py <save file>` prints every field as JSON and checks the checksums; `--fix <in> <out>` rewrites the checksums after an edit). Licence: MIT OR Apache-2.0.

**Sample save file:** [cartridge EEPROM (2,048 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/saves/pocket-no-naka-no-doraemon/pocket-no-naka-no-doraemon.eeprom). A real save, made by playing the game the normal way and checked by switching the game off and on. Load it as the game's save memory in your emulator or flash cart; it is a raw copy, the same size as the chip.

**How to save and load:**

- The game saves by itself: the cartridge memory is updated automatically each time the story reaches a checkpoint. There is no save menu to use.
- To load, choose つづきから (Continue) on the title screen; the story resumes from the last checkpoint.
- はじめから (New game) starts over, and the first checkpoint replaces the old save.
- The cartridge keeps a second, older copy from the start of the story; if the latest copy is damaged, Continue falls back to it.


Save blocks seen being loaded or saved (where they sit in save memory, and the [RAM address](Glossary#addresses-c0002837-0x0500-0x32078a) they are copied to):

- cartridge EEPROM 0x0-0x2bf (704 bytes) <-> RAM 0x0ce6
- cartridge EEPROM 0x400-0x6bf (704 bytes) <-> RAM 0x0ce6

**Checksum:** Each 704-byte save copy starts with the magic bytes 01 02 03 04 and carries a 16-bit checksum at offset +4: the sum of all 352 little-endian words of the copy, computed with the checksum word itself counted as zero (written by d000:9dfb, checked by d000:6938). Continue first tries the resume copy and falls back to the chapter copy (repairing the resume copy from it); if both copies fail the magic or checksum check the game shows a no-save error instead of loading.

Save code (segment:offset): writes `d000:9dfb`; reads `d000:68ef`.

**What the save holds:** 56 fields are mapped, including copy A chapter, copy B resume, magic, checksum, current scene, birthday, date text template, checkpoint, script position, meter, mood, checkpoint script position.

## Online features

Features that used the [WonderGate](Glossary#wondergate) mobile adapter. The original service is shut down; the last column says how hard it would be to make each one work again with a replacement server.

| Feature | Needs data from the server | Could it work again? |
|---|---|---|
| no online feature: WG lib present but unreachable; all URLs dead incl nifty dev-test strings | no | not without data we do not have |
| wg session: wgb01 nph-gettime URL in ROM (F build) | no | with moderate work |

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Save (EEPROM): SDK save library (reads a word from the WonderSwan's built-in EEPROM (monochrome-mode version)); SDK save library (standard build) (unlocks the cartridge save EEPROM for writing (write-enable); reads a word from the save EEPROM in the cartridge; writes a word to the save EEPROM in the cartridge; writes a word to the WonderSwan's built-in EEPROM).
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; starts playback of a sampled voice clip stored in a ROM bank; initialises/resets the sound system (clears all tracks, sets hardware defaults); stops sampled voice playback); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (10)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x3d5542 |
| sdk_sound_update_channel_mask | 0x3d5516 |
| sdk_sound_start_banked_voice | 0x3d57d8 |
| sdk_sound_init | 0x3d4de2 |
| sdk_sound_stop_voice | 0x3d5855 |
| ws_eeprom_read_word_internal | 0x3a105a |
| ws_eeprom_write_word_internal | 0x3a1087 |
| ws_eeprom_read_word | 0x3a1125 |
| ws_eeprom_write_word | 0x3a11cb |
| ws_eeprom_write_unlock | 0x3a10c9 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 273 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `0774` (held, 1 byte), `0775` (held, 1 byte), `0776` (held, 1 byte), `0778` (held, 1 byte), `0779` (held, 1 byte), `077a` (held, 1 byte), `077b` (held, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4.
- **ROM:** 4 MB (32 Mbit), Bandai 2001 mapper; SHA-1 `57338999b949589c36ce116a30f433e9618685e4`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [3](https://vgcollect.com/item/141885).

<details><summary>Text found in the ROM (10 strings: library 4, other 6)</summary>

| ROM offset | Text |
|---|---|
| 0x3decf9 | User-Agent: SWAN/1.0 |
| 0x3df7ee | http://wgb01.channel.or.jp:80/service/charge/nph-gettime |
| 0x3df827 | http://www.gwp3d.com/chater.asis |
| 0x3df848 | http://www.bea.hi-ho.ne.jp:80/log_inguz_1999/index.shtml |
| 0x3df883 | Host: www.bea.hi-ho.ne.jp |
| 0x3df8b7 | http://www.swan.channel.or.jp/ |
| 0x3df8d6 | http://homepage2.nifty.com/migaka/hp_test.html |
| 0x3df905 | http://hpcgi2.nifty.com/migaka/test.pl |
| 0x3df92c | http://homepage2.nifty.com/migaka/time.txt |
| 0x3df960 | wgb01.channel.or.jp |

</details>
