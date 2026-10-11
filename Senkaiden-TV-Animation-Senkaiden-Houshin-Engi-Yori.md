# Senkaiden: TV Animation Senkaiden Houshin Engi Yori

**Japanese title:** 仙界伝 〜TVアニメーション仙界伝封神演義より〜（せんかいでん てぃーぶいあにめーしょん せんかいでんほうしんえんぎより）

<a href="images/senkaiden-tv-animation-senkaiden-houshin-engi-yori/title-menus/f000464.png"><img src="images/senkaiden-tv-animation-senkaiden-houshin-engi-yori/title-menus/f000464.png" width="224" alt="Senkaiden: TV Animation Senkaiden Houshin Engi Yori screenshot"></a>

**Senkaiden: TV Animation Senkaiden Houshin Engi Yori** (Japanese: 仙界伝 〜TVアニメーション仙界伝封神演義より〜) is a WonderSwan game. **Release:** Japan: 24 February 2000. It was developed by Graphic Research and published by Bandai. The cartridge header declares battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `fc8b0b9b7efeac54812e7ae54153b7ae0cb9c12f`).

**What's documented here:** developer leftovers found in the code; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Hidden features and debug menus](#hidden-features-and-debug-menus) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/senkaiden-tv-animation-senkaiden-houshin-engi-yori/opening/f000116.png"><img src="images/senkaiden-tv-animation-senkaiden-houshin-engi-yori/opening/f000116.png" width="224" alt="Senkaiden: TV Animation Senkaiden Houshin Engi Yori screenshot"></a> <a href="images/senkaiden-tv-animation-senkaiden-houshin-engi-yori/opening/f000900.png"><img src="images/senkaiden-tv-animation-senkaiden-houshin-engi-yori/opening/f000900.png" width="224" alt="Senkaiden: TV Animation Senkaiden Houshin Engi Yori screenshot"></a> <a href="images/senkaiden-tv-animation-senkaiden-houshin-engi-yori/opening/f001998.png"><img src="images/senkaiden-tv-animation-senkaiden-houshin-engi-yori/opening/f001998.png" width="224" alt="Senkaiden: TV Animation Senkaiden Houshin Engi Yori screenshot"></a> <a href="images/senkaiden-tv-animation-senkaiden-houshin-engi-yori/opening/f002914.png"><img src="images/senkaiden-tv-animation-senkaiden-houshin-engi-yori/opening/f002914.png" width="224" alt="Senkaiden: TV Animation Senkaiden Houshin Engi Yori screenshot"></a> <a href="images/senkaiden-tv-animation-senkaiden-houshin-engi-yori/opening/f003094.png"><img src="images/senkaiden-tv-animation-senkaiden-houshin-engi-yori/opening/f003094.png" width="224" alt="Senkaiden: TV Animation Senkaiden Houshin Engi Yori screenshot"></a> <a href="images/senkaiden-tv-animation-senkaiden-houshin-engi-yori/opening/f003558.png"><img src="images/senkaiden-tv-animation-senkaiden-houshin-engi-yori/opening/f003558.png" width="224" alt="Senkaiden: TV Animation Senkaiden Houshin Engi Yori screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 49 pictures: [screenshot gallery](Senkaiden-TV-Animation-Senkaiden-Houshin-Engi-Yori-Screenshots).

## Hidden features and debug menus

### Unconfirmed leads

Lead only, not a usable feature. A working route has not been documented; these entries do not count toward feature totals or labels.

- **Debug mode message**: The message "デバッグモード中..." ("in debug mode...") sits among the battle messages, next to lines such as エラー発生！ and 敵が現れた！. It suggests the battle system once had a debug mode, but the setting that turns it on and the code that shows the message have not been found. (not reachable yet; lead only)

## Link play

Two players can play against each other with two consoles and a link cable.
Modes: 通信共闘 (co-op).
Menu text: 修行を続ける/通信共闘; 通信メイン機/通信サブ機.
Found in the game's link code and menus; not yet seen working.

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. Both emulators ran the same code in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Save (EEPROM): SDK save library (reads a word from the WonderSwan's built-in EEPROM (monochrome-mode version)); SDK save library (standard build) (unlocks the cartridge save EEPROM for writing (write-enable); reads a word from the save EEPROM in the cartridge; writes a word to the save EEPROM in the cartridge; writes a word to the WonderSwan's built-in EEPROM).

<details><summary>Library routines found in this ROM (8)</summary>

| Routine | ROM offset |
|---|---|
| ws_eeprom_read_word_internal | 0x1f030a |
| ws_eeprom_write_word_internal | 0x1f0337 |
| ws_eeprom_write_unlock | 0x1f0379 |
| ws_eeprom_read_word | 0x1f03d6 |
| ws_eeprom_write_word | 0x1f047c |
| sdk_ieep_registry_find | 0x1f018e |
| sdk_ieep_registry_pick_slot | 0x1f0250 |
| sdk_ieep_registry_update_rank | 0x1f01b9 |

</details>

- **Code analysis:** work in progress; 335 functions identified so far. How much of the game's code that covers is not known yet.
- **Button state in RAM:** `00dc` (held, 2 bytes), `00de` (held, 1 byte), `00df` (held, 1 byte), `00e0` (previous frame, 2 bytes), `00e4` (just pressed, 2 bytes), `00e6` (just pressed, 1 byte), `00e7` (just pressed, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 2 MiB (16 Mbit), Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `fc8b0b9b7efeac54812e7ae54153b7ae0cb9c12f`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games) [3](https://www.mobygames.com/game/229507/senkaiden-tv-animation-senkaiden-hoshin-engi-yori/credits/wonderswan/).

<details><summary>Text found in the ROM (1 strings: debug messages 1)</summary>

| ROM offset | Text |
|---|---|
| 0x1bce59 | デバッグモード中... |

</details>
