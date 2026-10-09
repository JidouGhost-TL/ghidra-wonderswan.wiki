# Tare Panda no Gunpey

**Japanese title:** たれぱんだのぐんぺい（たれぱんだのぐんぺい）

<a href="images/tare-panda-no-gunpey/title-menus/f000034.png"><img src="images/tare-panda-no-gunpey/title-menus/f000034.png" width="224" alt="Tare Panda no Gunpey screenshot"></a>

**Tare Panda no Gunpey** (Japanese: たれぱんだのぐんぺい) is a WonderSwan game. **Release:** Japan: 9 December 1999. It was probably developed by Koto Laboratory and published by Bandai. It saves to [EEPROM](Glossary#eeprom) on the cartridge (2 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `9622c65c939f05a9dfae288919ec5bd15c348f14`).

**What's documented here:** its online (WonderGate) features; screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Online features](#online-features) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/tare-panda-no-gunpey/opening/f004296.png"><img src="images/tare-panda-no-gunpey/opening/f004296.png" width="224" alt="Tare Panda no Gunpey screenshot"></a> <a href="images/tare-panda-no-gunpey/opening/f004896.png"><img src="images/tare-panda-no-gunpey/opening/f004896.png" width="224" alt="Tare Panda no Gunpey screenshot"></a> <a href="images/tare-panda-no-gunpey/opening/f007092.png"><img src="images/tare-panda-no-gunpey/opening/f007092.png" width="224" alt="Tare Panda no Gunpey screenshot"></a> <a href="images/tare-panda-no-gunpey/opening/f008032.png"><img src="images/tare-panda-no-gunpey/opening/f008032.png" width="224" alt="Tare Panda no Gunpey screenshot"></a> <a href="images/tare-panda-no-gunpey/opening/f008340.png"><img src="images/tare-panda-no-gunpey/opening/f008340.png" width="224" alt="Tare Panda no Gunpey screenshot"></a> <a href="images/tare-panda-no-gunpey/opening/f014574.png"><img src="images/tare-panda-no-gunpey/opening/f014574.png" width="224" alt="Tare Panda no Gunpey screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 46 pictures: [screenshot gallery](Tare-Panda-no-Gunpey-Screenshots).

## Online features

Features that used the [WonderGate](Glossary#wondergate) mobile adapter. The original service is shut down; the last column says how hard it would be to make each one work again with a replacement server.

| Feature | Needs data from the server | Could it work again? |
|---|---|---|
| dial config: 15-digit dial keypad persisted EEPROM words 0xF-0x17; empty defaults to ## | no | easily |
| score ranking | yes | easily |

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START). Its code checks X1, X2, X3, X4, Y1, Y2, Y3, Y4, A, START individually; B are read but no individual check for them was found.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Save (EEPROM): SDK save library (reads a word from the WonderSwan's built-in EEPROM (monochrome-mode version)); SDK save library (standard build) (unlocks the cartridge save EEPROM for writing (write-enable); reads a word from the save EEPROM in the cartridge; writes a word to the save EEPROM in the cartridge; writes a word to the WonderSwan's built-in EEPROM).
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick)); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (9)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x0f0f5d |
| ws_eeprom_read_word_internal | 0x09b26a |
| ws_eeprom_write_word_internal | 0x09b297 |
| ws_eeprom_write_unlock | 0x09b2d9 |
| ws_eeprom_read_word | 0x09b336 |
| ws_eeprom_write_word | 0x09b3dc |
| sdk_ieep_registry_find | 0x09b0ee |
| sdk_ieep_registry_pick_slot | 0x09b1b0 |
| sdk_ieep_registry_update_rank | 0x09b119 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 764 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `0136` (held, 2 bytes), `0138` (just pressed, 2 bytes), `013a` (held, 2 bytes); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 1 MB (8 Mbit), Bandai 2001 mapper; SHA-1 `9622c65c939f05a9dfae288919ec5bd15c348f14`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games).

<details><summary>Text found in the ROM (3 strings: library 3)</summary>

| ROM offset | Text |
|---|---|
| 0x9b963 | wgg01.channel.or.jp |
| 0x9b9b6 | User-Agent: SWAN/1.0 |
| 0x9b9cc | Content-Type: application/x-www-form-urlencoded |

</details>
