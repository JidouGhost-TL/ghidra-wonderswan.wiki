# Senkaiden Ni: TV Animation Senkaiden Houshin Engi Yori

**Japanese title:** 仙界伝 弐 〜TVアニメーション仙界伝封神演義より〜（せんかいでん に てぃーぶいあにめーしょん せんかいでんほうしんえんぎより）

<a href="images/senkaiden-ni-tv-animation-senkaiden-houshin-engi-yori/title-menus/f000150.png"><img src="images/senkaiden-ni-tv-animation-senkaiden-houshin-engi-yori/title-menus/f000150.png" width="224" alt="Senkaiden Ni: TV Animation Senkaiden Houshin Engi Yori screenshot"></a>

**Senkaiden Ni: TV Animation Senkaiden Houshin Engi Yori** (Japanese: 仙界伝 弐 〜TVアニメーション仙界伝封神演義より〜) is a WonderSwan Color game. **Release:** Japan: 21 December 2000. It was developed by Graphic Research and published by Bandai. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `df9e831842072d9af613effbee7162229849de58`).

**What's documented here:** 1 password with their effects; developer leftovers found in the code; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Hidden features and debug menus](#hidden-features-and-debug-menus) · [Passwords and codes](#passwords-and-codes) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/senkaiden-ni-tv-animation-senkaiden-houshin-engi-yori/opening/f000048.png"><img src="images/senkaiden-ni-tv-animation-senkaiden-houshin-engi-yori/opening/f000048.png" width="224" alt="Senkaiden Ni: TV Animation Senkaiden Houshin Engi Yori screenshot"></a> <a href="images/senkaiden-ni-tv-animation-senkaiden-houshin-engi-yori/opening/f000336.png"><img src="images/senkaiden-ni-tv-animation-senkaiden-houshin-engi-yori/opening/f000336.png" width="224" alt="Senkaiden Ni: TV Animation Senkaiden Houshin Engi Yori screenshot"></a> <a href="images/senkaiden-ni-tv-animation-senkaiden-houshin-engi-yori/opening/f000624.png"><img src="images/senkaiden-ni-tv-animation-senkaiden-houshin-engi-yori/opening/f000624.png" width="224" alt="Senkaiden Ni: TV Animation Senkaiden Houshin Engi Yori screenshot"></a> <a href="images/senkaiden-ni-tv-animation-senkaiden-houshin-engi-yori/opening/f000866.png"><img src="images/senkaiden-ni-tv-animation-senkaiden-houshin-engi-yori/opening/f000866.png" width="224" alt="Senkaiden Ni: TV Animation Senkaiden Houshin Engi Yori screenshot"></a> <a href="images/senkaiden-ni-tv-animation-senkaiden-houshin-engi-yori/opening/f001226.png"><img src="images/senkaiden-ni-tv-animation-senkaiden-houshin-engi-yori/opening/f001226.png" width="224" alt="Senkaiden Ni: TV Animation Senkaiden Houshin Engi Yori screenshot"></a> <a href="images/senkaiden-ni-tv-animation-senkaiden-houshin-engi-yori/opening/f002254.png"><img src="images/senkaiden-ni-tv-animation-senkaiden-houshin-engi-yori/opening/f002254.png" width="224" alt="Senkaiden Ni: TV Animation Senkaiden Houshin Engi Yori screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 37 pictures: [screenshot gallery](Senkaiden-Ni-TV-Animation-Senkaiden-Houshin-Engi-Yori-Screenshots).

## Hidden features and debug menus

Developer leftovers found in the game code. None of them can be reached in the game yet, and there is no patch for them.

- **Music shop (not a debug feature)**: The words サウンド and テスト found in the cartridge belong to the in-game music shop, where you buy songs and can listen to them first; the screen also uses 曲番号 / 曲名 (track number / track name). It is a normal part of the game, not a hidden sound test. (works on the unmodified game)

## Passwords and codes

Status labels are explained on the [Passwords](Passwords) page.

### Owner name in the console's personal data

1 code: 1 from an outside source, not verified.

**Where to enter:**

1. Hold START while switching the console on: the console's own personal-data screen opens
2. Set the owner name to the code
3. Then start the game and play to the 残光石 (afterglow stone) event

**Keyboard:** The console's own owner-name keyboard

**Confirming:** not recorded

| # | Type this | What it does | Status |
|---|---|---|---|
| 1 | `SWJ-BAN022` | SWJ-BAN022 is the product code of the first Senkaiden. With it as the owner name, the 残光石 (afterglow stone) event gives the item 夢のかけ橋 (bridge of dreams) and 太上老君 (Taijou Roukun) can join the party (from a published list, not tested). | From an outside source, not verified |

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. Possible cause of the difference: interrupt timing. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Save (EEPROM): SDK save library (reads a word from the WonderSwan's built-in EEPROM (monochrome-mode version)); SDK save library (standard build) (unlocks the cartridge save EEPROM for writing (write-enable); reads a word from the save EEPROM in the cartridge; writes a word to the save EEPROM in the cartridge; writes a word to the WonderSwan's built-in EEPROM).

<details><summary>Library routines found in this ROM (11)</summary>

| Routine | ROM offset |
|---|---|
| ws_eeprom_read_word_internal | 0x3f032a |
| ws_eeprom_write_word_internal | 0x3f0357 |
| ws_eeprom_write_unlock | 0x3f0399 |
| ws_eeprom_read_word | 0x3f03f6 |
| ws_eeprom_write_word | 0x3f049c |
| sdk_ieep_registry_find | 0x3f01ae |
| sdk_ieep_registry_find | 0x3f06ce |
| sdk_ieep_registry_pick_slot | 0x3f0270 |
| sdk_ieep_registry_pick_slot | 0x3f0790 |
| sdk_ieep_registry_update_rank | 0x3f01d9 |
| sdk_ieep_registry_update_rank | 0x3f06f9 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 327 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `00dc` (held, 2 bytes), `00de` (held, 1 byte), `00df` (held, 1 byte), `00e0` (previous frame, 2 bytes), `00e4` (just pressed, 2 bytes), `00e6` (just pressed, 1 byte), `00e7` (just pressed, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 4 MB (32 Mbit), Bandai 2001 mapper; SHA-1 `df9e831842072d9af613effbee7162229849de58`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [3](https://www.wsx.wiki/game/senkaiden-ni) [4](https://www.PriceCharting.com/game/wonderswan-color/senkaiden-ni).
