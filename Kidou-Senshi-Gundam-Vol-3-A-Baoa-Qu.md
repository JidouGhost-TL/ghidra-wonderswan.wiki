# Kidou Senshi Gundam Vol. 3: A Baoa Qu

**Japanese title:** 機動戦士ガンダムVol.3 A BAOA QU（きどうせんしがんだむ ぼりゅーむすりー あばおあくー） *(from one source; not confirmed by a second)*

<a href="images/kidou-senshi-gundam-vol-3-a-baoa-qu/title-menus/f000444.png"><img src="images/kidou-senshi-gundam-vol-3-a-baoa-qu/title-menus/f000444.png" width="224" alt="Kidou Senshi Gundam Vol. 3: A Baoa Qu screenshot"></a>

**Kidou Senshi Gundam Vol. 3: A Baoa Qu** (Japanese: 機動戦士ガンダムVol.3 A BAOA QU) is a WonderSwan Color game. **Release:** Japan: 25 May 2002. It was probably developed by Digitalware and published by Bandai. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `35443e2ef8a20a0ad82da1274b2768c16239dd46`).

**What's documented here:** partial notes on its save data; its online (WonderGate) features; developer leftovers found in the code; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Hidden features and debug menus](#hidden-features-and-debug-menus) · [Save data](#save-data) · [Online features](#online-features) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/kidou-senshi-gundam-vol-3-a-baoa-qu/opening/f000760.png"><img src="images/kidou-senshi-gundam-vol-3-a-baoa-qu/opening/f000760.png" width="224" alt="Kidou Senshi Gundam Vol. 3: A Baoa Qu screenshot"></a> <a href="images/kidou-senshi-gundam-vol-3-a-baoa-qu/opening/f001336.png"><img src="images/kidou-senshi-gundam-vol-3-a-baoa-qu/opening/f001336.png" width="224" alt="Kidou Senshi Gundam Vol. 3: A Baoa Qu screenshot"></a> <a href="images/kidou-senshi-gundam-vol-3-a-baoa-qu/opening/f001650.png"><img src="images/kidou-senshi-gundam-vol-3-a-baoa-qu/opening/f001650.png" width="224" alt="Kidou Senshi Gundam Vol. 3: A Baoa Qu screenshot"></a> <a href="images/kidou-senshi-gundam-vol-3-a-baoa-qu/opening/f002306.png"><img src="images/kidou-senshi-gundam-vol-3-a-baoa-qu/opening/f002306.png" width="224" alt="Kidou Senshi Gundam Vol. 3: A Baoa Qu screenshot"></a> <a href="images/kidou-senshi-gundam-vol-3-a-baoa-qu/opening/f002486.png"><img src="images/kidou-senshi-gundam-vol-3-a-baoa-qu/opening/f002486.png" width="224" alt="Kidou Senshi Gundam Vol. 3: A Baoa Qu screenshot"></a> <a href="images/kidou-senshi-gundam-vol-3-a-baoa-qu/opening/f002578.png"><img src="images/kidou-senshi-gundam-vol-3-a-baoa-qu/opening/f002578.png" width="224" alt="Kidou Senshi Gundam Vol. 3: A Baoa Qu screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 59 pictures: [screenshot gallery](Kidou-Senshi-Gundam-Vol-3-A-Baoa-Qu-Screenshots).

## Hidden features and debug menus

Developer leftovers found in the game code. None of them can be reached in the game yet, and there is no patch for them.

- **WonderGate error message (not a debug feature)**: Not a debug feature: the message 認証に失敗しました。 (authentication failed) is one of the game's ordinary error messages for the WonderGate mobile-network adapter, next to messages such as 圏外です and 応答がありません. (works on the unmodified game)

## Save data

**Detailed save map:** [Kidou Senshi Gundam Vol. 3: A Baoa Qu save map](Kidou-Senshi-Gundam-Vol-3-A-Baoa-Qu-Save-map): every field, where it sits and what it means.


No checksum over the save blocks was found.

**What the save holds:** 456 fields are mapped; their meanings are not named yet.

## Online features

Features that used the [WonderGate](Glossary#wondergate) mobile adapter. The original service is shut down; the last column says how hard it would be to make each one work again with a replacement server.

| Feature | Needs data from the server | Could it work again? |
|---|---|---|
| sub scenario download: 4 recollection scenarios, server lottery; endpoint absent from ROM | yes | not without data we do not have |

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - System: SDK boot code (shows the 'colour-only' warning screen when a WonderSwan Color game is started on a monochrome WonderSwan); graphics for the colour-only warning screen (tile set used by the monochrome fallback); graphics for the colour-only warning screen (the part shared by the older tile sets).

<details><summary>Library routines found in this ROM (1)</summary>

| Routine | ROM offset |
|---|---|
| sdk_display_mono_fallback | 0x7fe33f |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 196 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **ROM:** 8 MB (64 Mbit), Bandai 2001 mapper; SHA-1 `35443e2ef8a20a0ad82da1274b2768c16239dd46`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [3](https://kotaku.com/games/kidou-senshi-gundam-vol-3-a-baoa-qu).

<details><summary>Text found in the ROM (24 strings: staff credits 22, debug messages 1, library 1)</summary>

| ROM offset | Text |
|---|---|
| 0x7ad506 | User-Agent: SWAN/1.0 |
| 0x7ea7f1 | ■デザイン・シナリオ構成■ |
| 0x7ea81a | ■企画・ゲームデザイン■ |
| 0x7ea84b | ■プログラム■ |
| 0x7ea870 | ■スクリプト協力■ |
| 0x7ea8e6 | 有限会社Ｐ・Ｐ・Ｍ |
| 0x7ea92f | ■グラフィック■ |
| 0x7ea949 | なかざわ　みゆき▼ |
| 0x7ea9a3 | ■絵コンテ・原画協力■ |
| 0x7ea9c8 | ■サウンド制作■ |
| 0x7ea9d9 | 有限会社ライトリンク・ |
| 0x7ea9f0 | ミュージック▼ |
| 0x7eaa89 | デジタルウェア株式会社 |
| 0x7eab70 | ■制作協力■ |
| 0x7eab7d | 株式会社サンライズ |
| 0x7eabfe | 有限会社ボトルキューブ |
| 0x7eac25 | 株式会社アイ・ティー・エル |
| 0x7eac4d | ■制作■ |
| 0x7eac56 | アロワナ株式会社 |
| 0x7eac6a | ■ディレクター■ |
| 0x7eac89 | ■ラインプロデューサー■ |
| 0x7eacb0 | ■プロデューサー■ |
| 0x7eace6 | 株式会社バンダイ |
| 0x7ec467 | 認証に失敗しました。 |

</details>
