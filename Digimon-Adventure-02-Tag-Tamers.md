# Digimon Adventure 02: Tag Tamers

**Japanese title:** デジモンアドベンチャー02 タッグテイマーズ（でじもんあどべんちゃー ぜろつー たっぐていまーず） *(from one source; not confirmed by a second)*

<a href="images/digimon-adventure-02-tag-tamers/title-menus/f000850.png"><img src="images/digimon-adventure-02-tag-tamers/title-menus/f000850.png" width="224" alt="Digimon Adventure 02: Tag Tamers screenshot"></a>

**Digimon Adventure 02: Tag Tamers** (Japanese: デジモンアドベンチャー02 タッグテイマーズ) is a WonderSwan game. **Release:** Japan: 3 August 2000. It was probably developed by SIMS and published by Bandai. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan, revision 1 ([retail ROM](Glossary#retail-rom) SHA-1 `44a5502b70ea75926b87377e3f634c8093bc574a`).

**What's documented here:** cheat code that work on the unmodified game; 4 passwords with their effects; a sample save file and the full save format, with C structs and a parser; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Hidden features and debug menus](#hidden-features-and-debug-menus) · [Passwords and codes](#passwords-and-codes) · [Save data](#save-data) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/digimon-adventure-02-tag-tamers/opening/f000054.png"><img src="images/digimon-adventure-02-tag-tamers/opening/f000054.png" width="224" alt="Digimon Adventure 02: Tag Tamers screenshot"></a> <a href="images/digimon-adventure-02-tag-tamers/opening/f000330.png"><img src="images/digimon-adventure-02-tag-tamers/opening/f000330.png" width="224" alt="Digimon Adventure 02: Tag Tamers screenshot"></a> <a href="images/digimon-adventure-02-tag-tamers/opening/f002890.png"><img src="images/digimon-adventure-02-tag-tamers/opening/f002890.png" width="224" alt="Digimon Adventure 02: Tag Tamers screenshot"></a> <a href="images/digimon-adventure-02-tag-tamers/opening/f005278.png"><img src="images/digimon-adventure-02-tag-tamers/opening/f005278.png" width="224" alt="Digimon Adventure 02: Tag Tamers screenshot"></a> <a href="images/digimon-adventure-02-tag-tamers/opening/f006178.png"><img src="images/digimon-adventure-02-tag-tamers/opening/f006178.png" width="224" alt="Digimon Adventure 02: Tag Tamers screenshot"></a> <a href="images/digimon-adventure-02-tag-tamers/title-menus/f000850.png"><img src="images/digimon-adventure-02-tag-tamers/title-menus/f000850.png" width="224" alt="Digimon Adventure 02: Tag Tamers screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 46 pictures: [screenshot gallery](Digimon-Adventure-02-Tag-Tamers-Screenshots).

## Hidden features and debug menus

These work on the unmodified game. Button names (X1-X4, Y1-Y4) are explained in the [glossary](Glossary#buttons-x1-x4-y1-y4-a-b-start).

### Cheat code

**Hidden in the unmodified game** (no patch needed) · Not reachable yet.

**How to get there:** route not recorded yet.

**How to leave:** not recorded; switching the console off always works.

## Passwords and codes

Status labels are explained on the [Passwords](Passwords) page.

### WonderGate ID entry (from an outside list, not found)

4 codes: 4 from an outside source, not verified.

**Where to enter:**

1. Not found in the game. An outside list names a WonderGate ID input (ワンダーゲートのID入力), but the title menu (はじめから / つづきから / ワンダーウェーブ), the ワンダーウェーブ menu (ポータブル / ワンダーウェーブ / やめる: an infrared link with the portable Digimon toy) and the in-game field menu (じょうたい, じんけい, アイテム, セーブ, アーマー, やめる) have no ID input

**Keyboard:** not known

**Confirming:** not known

| # | Type this | What it does | Status |
|---|---|---|---|
| 1 | `ヨッシー` | According to the outside list: a battle against the unit of editor-in-chief Yoshikura (吉倉編集長ユニットと対戦). | From an outside source, not verified |
| 2 | `やぶのてんま` | According to the outside list: a battle against Dr Yabuno's unit (やぶの先生のユニットと対戦). | From an outside source, not verified |
| 3 | `ボルケーノおおた` | According to the outside list: a battle against Volcano Ota's unit (ボルケーノ太田のユニットと対戦). | From an outside source, not verified |
| 4 | `デジモンキー` | According to the outside list: a battle against Digimonkey's unit (デジモンキーのユニットと対戦). | From an outside source, not verified |

## Save data

**Detailed save map:** [Digimon Adventure 02: Tag Tamers save map](Digimon-Adventure-02-Tag-Tamers-Save-map): every field, where it sits and what it means.

**Save format files:** [save.h](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/digimon-adventure-02-tag-tamers/save.h) (C structs of the whole save, every field commented) and [parse_save.py](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/digimon-adventure-02-tag-tamers/parse_save.py) (Python 3, no dependencies: `python3 parse_save.py <save file>` prints every field as JSON and checks the checksums; `--fix <in> <out>` rewrites the checksums after an edit). Licence: MIT OR Apache-2.0.

**Sample save file:** [cartridge SRAM (32,768 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/saves/digimon-adventure-02-tag-tamers/digimon-adventure-02-tag-tamers.sram). A real save, made by playing the game the normal way and checked by switching the game off and on. Load it as the game's save memory in your emulator or flash cart; it is a raw copy, the same size as the chip.

**How to save and load:**

- In the field, press A with nothing to talk to: the menu opens (じょうたい / じんけい / アイテム / セーブ / アーマー / やめる).
- Choose セーブ (Save), confirm the progress question, then choose OK.
- The game shows セーブしました! and asks whether to keep playing (ゲームを つづけますか?).
- The cartridge keeps two identical copies; if one is damaged at power-on the game repairs it from the other.
- To load, choose つづきから (Continue) on the title screen; you resume where you saved. はじめから starts over.


**Checksum:** Each copy ends with a CRC-16/KERMIT (init 0, reflected poly 0x8408) computed over the length bytes, the data and the 03 end marker, stored high result byte first (code d000:04D8/0504, tables d000:0518/0618). On mismatch the checker d000:7EC6 reports code 3 and the loader d000:80B2 repairs the bad copy from the good one; if both copies are bad the save is rejected.

**What the save holds:** 86 fields are mapped, including game work memory, copy start marker, copy length, game tag, active tamer, Ryo Digimon party, record: in use, record: species, record: name, record: byte 1D, record: flags, record: step counter, Ken Digimon party, Ryo party count and more.

## Controls

The game reads all eleven buttons (X1-X4, Y1-Y4, A, B and START). Its code checks X1, X2, X3, X4, Y1, Y2, Y3, A, B individually; Y4, START are read but no individual check for them was found.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. Both emulators ran the same code in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Save (EEPROM): SDK save library (reads a word from the WonderSwan's built-in EEPROM (monochrome-mode version)); SDK save library (standard build) (unlocks the cartridge save EEPROM for writing (write-enable); reads a word from the save EEPROM in the cartridge; writes a word to the save EEPROM in the cartridge; writes a word to the WonderSwan's built-in EEPROM).

<details><summary>Library routines found in this ROM (9)</summary>

| Routine | ROM offset |
|---|---|
| ws_eeprom_read_word_internal | 0x1d3ad0 |
| ws_eeprom_write_word_internal | 0x1d3afd |
| ws_eeprom_write_unlock | 0x1d3b3f |
| ws_eeprom_read_word | 0x1d3b9c |
| ws_eeprom_write_word | 0x1d3c42 |
| sdk_ieep_registry_find | 0x1d3954 |
| sdk_ieep_registry_pick_slot | 0x1d3a16 |
| sdk_ieep_registry_update_rank | 0x1d397f |
| _LMUL | 0x16f994 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 193 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `0600` (held, 2 bytes), `0604` (held, 1 byte), `0605` (held, 1 byte), `0606` (changed, 1 byte), `0607` (changed, 1 byte), `0608` (held|changed, 1 byte), `0609` (held|changed, 1 byte), `09f0` (changed, 1 byte), `09f1` (changed, 1 byte), `09f2` (held, 1 byte), `09f3` (held, 1 byte), `09f4` (held|changed, 1 byte), `09f5` (held|changed, 1 byte), `109f0` (changed, 1 byte), `109f1` (changed, 1 byte), `109f2` (held, 1 byte), `109f3` (held, 1 byte), `109f4` (held|changed, 1 byte), `109f5` (held|changed, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 2 MB (16 Mbit), Bandai 2001 mapper; SHA-1 `44a5502b70ea75926b87377e3f634c8093bc574a`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games).
