# Kidou Senshi Gundam SEED

**Japanese title:** 機動戦士ガンダムSEED（きどうせんしがんだむ しーど）

<a href="images/kidou-senshi-gundam-seed/title-menus/f000264.png"><img src="images/kidou-senshi-gundam-seed/title-menus/f000264.png" width="224" alt="Kidou Senshi Gundam SEED screenshot"></a>

**Kidou Senshi Gundam SEED** (Japanese: 機動戦士ガンダムSEED) is a WonderSwan Color game. **Release:** Japan: 15 March 2003. It was developed by Arowana and published by Bandai. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `e933ff8eace56a462019ae4654b0bab1b21b1d6c`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/kidou-senshi-gundam-seed/opening/f000294.png"><img src="images/kidou-senshi-gundam-seed/opening/f000294.png" width="224" alt="Kidou Senshi Gundam SEED screenshot"></a> <a href="images/kidou-senshi-gundam-seed/opening/f001374.png"><img src="images/kidou-senshi-gundam-seed/opening/f001374.png" width="224" alt="Kidou Senshi Gundam SEED screenshot"></a> <a href="images/kidou-senshi-gundam-seed/opening/f001554.png"><img src="images/kidou-senshi-gundam-seed/opening/f001554.png" width="224" alt="Kidou Senshi Gundam SEED screenshot"></a> <a href="images/kidou-senshi-gundam-seed/opening/f002612.png"><img src="images/kidou-senshi-gundam-seed/opening/f002612.png" width="224" alt="Kidou Senshi Gundam SEED screenshot"></a> <a href="images/kidou-senshi-gundam-seed/opening/f003014.png"><img src="images/kidou-senshi-gundam-seed/opening/f003014.png" width="224" alt="Kidou Senshi Gundam SEED screenshot"></a> <a href="images/kidou-senshi-gundam-seed/opening/f003112.png"><img src="images/kidou-senshi-gundam-seed/opening/f003112.png" width="224" alt="Kidou Senshi Gundam SEED screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 22 pictures: [screenshot gallery](Kidou-Senshi-Gundam-SEED-Screenshots).

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. Possible cause of the difference: timing. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - System: SDK boot code (shows the 'colour-only' warning screen when a WonderSwan Color game is started on a monochrome WonderSwan); graphics for the colour-only warning screen (tile set used by the monochrome fallback); graphics for the colour-only warning screen (screen layout plus the later tile set).

<details><summary>Library routines found in this ROM (1)</summary>

| Routine | ROM offset |
|---|---|
| sdk_display_mono_fallback | 0x3406cc |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 307 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `05db` (held, 1 byte), `05dc` (held, 1 byte), `05dd` (held, 1 byte), `c5d8` (held, 2 bytes), `c5da` (held, 1 byte), `c5db` (just pressed, 2 bytes), `c5dd` (just pressed, 1 byte); bit values (hex): 1=X1, 2=X2, 4=X3, 8=X4.
- **ROM:** 4 MB (32 Mbit), Bandai 2001 mapper; SHA-1 `e933ff8eace56a462019ae4654b0bab1b21b1d6c`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games).

<details><summary>Text found in the ROM (21 strings: staff credits 21)</summary>

| ROM offset | Text |
|---|---|
| 0x38b787 | ■企画・ディレクション■▽畑上　真二▽▽ |
| 0x38b7b0 | ■プログラム■▽関　拓志▽橋本　直昭▽ |
| 0x38b7de | ■プログラム■▽阿部　隆光▽▽ |
| 0x38b7fd | ■グラフィック■▽有限会社ボトルキューブ▽稲葉　修吾▽ |
| 0x38b83b | ■グラフィック■▽青木　威▽伊藤　潤一▽ |
| 0x38b864 | ■グラフィック■▽角川　伸一▽大宮　千尋▽ |
| 0x38b896 | ■サウンド制作■▽有限会社ライトリンク▽・ミュージック▽ |
| 0x38b8cf | ■サウンド制作■▽保坂　求美▽▽ |
| 0x38b936 | ■スペシャルサンクス■▽有限会社ボトルキューブ▽川口　達也▽ |
| 0x38b97a | ■制作協力■▽株式会社▽創通エージェンシー▽ |
| 0x38b9a7 | ■制作協力■▽株式会社サンライズ▽森田　彰啓▽ |
| 0x38b9dd | ■制作協力■▽株式会社サンライズ▽下村　敬治▽ |
| 0x38ba0c | ■制作協力■▽有限会社ボトルキューブ▽▽ |
| 0x38ba3c | ■制作協力■▽（株）アイ・ティー・エル▽▽ |
| 0x38ba67 | ■制作■▽アロワナ株式会社▽▽ |
| 0x38bab4 | ■スペシャルサンクス■▽株式会社バンダイ▽坂入　俊光▽ |
| 0x38baf2 | ■スペシャルサンクス■▽株式会社バンダイ▽堀内　美康▽ |
| 0x38bb29 | ■スペシャルサンクス■▽株式会社バンダイ▽津久井　街子▽ |
| 0x38bb69 | ■スペシャルサンクス■▽株式会社バンダイ▽笹野井　隆広▽ |
| 0x38bba2 | ■スペシャルサンクス■▽株式会社バンダイ▽梅田　昌史▽ |
| 0x38bbe0 | ■プロデューサー■▽株式会社バンダイ▽洲崎　敦彦▽ |

</details>
