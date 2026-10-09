# Digimon Adventure 02: Tag Tamers

**Japanese title:** デジモンアドベンチャー02 タッグテイマーズ（でじもんあどべんちゃー ぜろつー たっぐていまーず） *(from one source; not confirmed by a second)*

<a href="images/digimon-adventure-02-tag-tamers/title-menus/f000850.png"><img src="images/digimon-adventure-02-tag-tamers/title-menus/f000850.png" width="224" alt="Digimon Adventure 02: Tag Tamers screenshot"></a>

**Digimon Adventure 02: Tag Tamers** (Japanese: デジモンアドベンチャー02 タッグテイマーズ) is a WonderSwan game. **Release:** Japan: 3 August 2000. It was probably developed by SIMS and published by Bandai. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan, revision 1 ([retail ROM](Glossary#retail-rom) SHA-1 `44a5502b70ea75926b87377e3f634c8093bc574a`).

**What's documented here:** 4 passwords with their effects; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Passwords and codes](#passwords-and-codes) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/digimon-adventure-02-tag-tamers/opening/f000054.png"><img src="images/digimon-adventure-02-tag-tamers/opening/f000054.png" width="224" alt="Digimon Adventure 02: Tag Tamers screenshot"></a> <a href="images/digimon-adventure-02-tag-tamers/opening/f000330.png"><img src="images/digimon-adventure-02-tag-tamers/opening/f000330.png" width="224" alt="Digimon Adventure 02: Tag Tamers screenshot"></a> <a href="images/digimon-adventure-02-tag-tamers/opening/f002890.png"><img src="images/digimon-adventure-02-tag-tamers/opening/f002890.png" width="224" alt="Digimon Adventure 02: Tag Tamers screenshot"></a> <a href="images/digimon-adventure-02-tag-tamers/opening/f005278.png"><img src="images/digimon-adventure-02-tag-tamers/opening/f005278.png" width="224" alt="Digimon Adventure 02: Tag Tamers screenshot"></a> <a href="images/digimon-adventure-02-tag-tamers/opening/f006178.png"><img src="images/digimon-adventure-02-tag-tamers/opening/f006178.png" width="224" alt="Digimon Adventure 02: Tag Tamers screenshot"></a> <a href="images/digimon-adventure-02-tag-tamers/title-menus/f000850.png"><img src="images/digimon-adventure-02-tag-tamers/title-menus/f000850.png" width="224" alt="Digimon Adventure 02: Tag Tamers screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 15 pictures: [screenshot gallery](Digimon-Adventure-02-Tag-Tamers-Screenshots).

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

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START). Its code checks X1, X2, X3, X4, Y1, Y2, Y3, A, B individually; Y4, START are read but no individual check for them was found.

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
