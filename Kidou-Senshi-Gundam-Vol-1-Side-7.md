# Kidou Senshi Gundam Vol. 1: Side 7

**Japanese title:** 機動戦士ガンダムVol.1 SIDE7（きどうせんしがんだむ ぼりゅーむわん さいどせぶん）

<a href="images/kidou-senshi-gundam-vol-1-side-7/title-menus/f000786.png"><img src="images/kidou-senshi-gundam-vol-1-side-7/title-menus/f000786.png" width="224" alt="Kidou Senshi Gundam Vol. 1: Side 7 screenshot"></a>

**Kidou Senshi Gundam Vol. 1: Side 7** (Japanese: 機動戦士ガンダムVol.1 SIDE7) is a WonderSwan Color game. **Release:** Japan: 1 February 2001. It was developed by Digitalware and published by Bandai. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `29e72e7f96f145a0ff56e447f577310df2ec463b`).

**What's documented here:** its online (WonderGate) features; screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Online features](#online-features) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/kidou-senshi-gundam-vol-1-side-7/opening/f000182.png"><img src="images/kidou-senshi-gundam-vol-1-side-7/opening/f000182.png" width="224" alt="Kidou Senshi Gundam Vol. 1: Side 7 screenshot"></a> <a href="images/kidou-senshi-gundam-vol-1-side-7/opening/f000902.png"><img src="images/kidou-senshi-gundam-vol-1-side-7/opening/f000902.png" width="224" alt="Kidou Senshi Gundam Vol. 1: Side 7 screenshot"></a> <a href="images/kidou-senshi-gundam-vol-1-side-7/opening/f001148.png"><img src="images/kidou-senshi-gundam-vol-1-side-7/opening/f001148.png" width="224" alt="Kidou Senshi Gundam Vol. 1: Side 7 screenshot"></a> <a href="images/kidou-senshi-gundam-vol-1-side-7/opening/f001442.png"><img src="images/kidou-senshi-gundam-vol-1-side-7/opening/f001442.png" width="224" alt="Kidou Senshi Gundam Vol. 1: Side 7 screenshot"></a> <a href="images/kidou-senshi-gundam-vol-1-side-7/opening/f001982.png"><img src="images/kidou-senshi-gundam-vol-1-side-7/opening/f001982.png" width="224" alt="Kidou Senshi Gundam Vol. 1: Side 7 screenshot"></a> <a href="images/kidou-senshi-gundam-vol-1-side-7/opening/f003336.png"><img src="images/kidou-senshi-gundam-vol-1-side-7/opening/f003336.png" width="224" alt="Kidou Senshi Gundam Vol. 1: Side 7 screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 23 pictures: [screenshot gallery](Kidou-Senshi-Gundam-Vol-1-Side-7-Screenshots).

## Online features

Features that used the [WonderGate](Glossary#wondergate) mobile adapter. The original service is shut down; the last column says how hard it would be to make each one work again with a replacement server.

| Feature | Needs data from the server | Could it work again? |
|---|---|---|
| wg connect unlock | no | easily |
| wg session: wgb01 host in ROM (S-prime build) | no | with moderate work |

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - System: SDK boot code (shows the 'colour-only' warning screen when a WonderSwan Color game is started on a monochrome WonderSwan); graphics for the colour-only warning screen (tile set used by the monochrome fallback); graphics for the colour-only warning screen (the part shared by the older tile sets).

<details><summary>Library routines found in this ROM (2)</summary>

| Routine | ROM offset |
|---|---|
| sdk_display_mono_fallback | 0x3fb4a1 |
| wg_socket_create | 0x3fb8ee |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 161 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **ROM:** 4 MB (32 Mbit), Bandai 2001 mapper; SHA-1 `29e72e7f96f145a0ff56e447f577310df2ec463b`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [3](https://de.wikipedia.org/wiki/Liste_der_WonderSwan-Spiele).

<details><summary>Text found in the ROM (19 strings: staff credits 16, library 3)</summary>

| ROM offset | Text |
|---|---|
| 0x3f675f | ■制作■ |
| 0x3f6768 | アロワナ株式会社▼ |
| 0x3f677b | ■ゲームデザイン・シナリオ構成・演出■ |
| 0x3f67eb | ■開発■ |
| 0x3f67f4 | デジタルウェア株式会社▼ |
| 0x3f680d | ■企画・戦闘スクリプト■ |
| 0x3f6831 | ■プログラム■ |
| 0x3f685b | ■グラフィック■ |
| 0x3f68d7 | ■サウンド制作■ |
| 0x3f68e8 | 有限会社ライトリンク・ミュージック▼ |
| 0x3f69e5 | ■制作協力■ |
| 0x3f69f2 | 株式会社サンライズ▼ |
| 0x3f6a46 | 株式会社創通エージェンシー▼ |
| 0x3f6ac1 | ■ディレクター■ |
| 0x3f6adf | ■プロデューサー■ |
| 0x3f6b16 | 株式会社バンダイ＃ |
| 0x3fbf5e | wgb01.channel.or.jp |
| 0x3fbf72 | wgg01.channel.or.jp |
| 0x3fc126 | User-Agent: SWAN/1.0 |

</details>
