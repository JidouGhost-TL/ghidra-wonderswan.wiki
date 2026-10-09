# Fire Pro Wrestling for WonderSwan

**Japanese title:** ファイヤープロレスリング for ワンダースワン（ふぁいやーぷろれすりんぐ ふぉー わんだーすわん）

<a href="images/fire-pro-wrestling-for-wonderswan/title-menus/f000232.png"><img src="images/fire-pro-wrestling-for-wonderswan/title-menus/f000232.png" width="224" alt="Fire Pro Wrestling for WonderSwan screenshot"></a>

**Fire Pro Wrestling for WonderSwan** (Japanese: ファイヤープロレスリング for ワンダースワン) is a WonderSwan game. **Release:** Japan: 31 August 2000. It was developed by Human Entertainment and published by Kaga Tech. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan, revision 5 ([retail ROM](Glossary#retail-rom) SHA-1 `fbb745b016cc710ff6f82ec3091a181415d8de61`).

**What's documented here:** debug name codes (デバッグ１/２/３), music test that work on the unmodified game; partial notes on its save data; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Hidden features and debug menus](#hidden-features-and-debug-menus) · [Save data](#save-data) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/fire-pro-wrestling-for-wonderswan/title-menus/f000232.png"><img src="images/fire-pro-wrestling-for-wonderswan/title-menus/f000232.png" width="224" alt="Fire Pro Wrestling for WonderSwan screenshot"></a> <a href="images/fire-pro-wrestling-for-wonderswan/opening/f000470.png"><img src="images/fire-pro-wrestling-for-wonderswan/opening/f000470.png" width="224" alt="Fire Pro Wrestling for WonderSwan screenshot"></a> <a href="images/fire-pro-wrestling-for-wonderswan/opening/f000530.png"><img src="images/fire-pro-wrestling-for-wonderswan/opening/f000530.png" width="224" alt="Fire Pro Wrestling for WonderSwan screenshot"></a> <a href="images/fire-pro-wrestling-for-wonderswan/opening/f000868.png"><img src="images/fire-pro-wrestling-for-wonderswan/opening/f000868.png" width="224" alt="Fire Pro Wrestling for WonderSwan screenshot"></a> <a href="images/fire-pro-wrestling-for-wonderswan/opening/f001140.png"><img src="images/fire-pro-wrestling-for-wonderswan/opening/f001140.png" width="224" alt="Fire Pro Wrestling for WonderSwan screenshot"></a> <a href="images/fire-pro-wrestling-for-wonderswan/title-menus/f000290.png"><img src="images/fire-pro-wrestling-for-wonderswan/title-menus/f000290.png" width="224" alt="Fire Pro Wrestling for WonderSwan screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 61 pictures: [screenshot gallery](Fire-Pro-Wrestling-for-WonderSwan-Screenshots).

## Hidden features and debug menus

These work on the unmodified game. Button names (X1-X4, Y1-Y4) are explained in the [glossary](Glossary#buttons-x1-x4-y1-y4-a-b-start).

<table>
<tr><td><a href="#debug-name-codes-デバッグ１２３"><img src="images/fire-pro-wrestling-for-wonderswan/debug/password-debug1-typed.png" width="224" alt="Debug name codes (デバッグ１/２/３)"><br><sub>Debug name codes (デバッグ１/２/３)</sub></a></td><td><a href="#music-test"><img src="images/fire-pro-wrestling-for-wonderswan/debug/option-menu-music-test-retail.png" width="224" alt="Music test"><br><sub>Music test</sub></a></td></tr>
</table>

### Debug name codes (デバッグ１/２/３)

**Hidden in the unmodified game** (no patch needed) · Tested in an emulator.

Three hidden codes typed as a promotion name switch on developer options, which are kept in the save. デバッグ３: hold START+Y1 during a match to win at once. デバッグ１: after every match a "ゲームモニタ" (game monitor) screen pages through about 16 match statistics. デバッグ２: copies wrestler stats at the start of a match; no visible effect was found.

**How to get there**:

1. Switch on the console; press START to skip the opening and START again at PUSH START BUTTON
2. Press A on MASTER OF RING, X2 to FREE, and A: the promotion name keyboard 興行名変更 opens with the name ファイプロツアーズ2000
3. Press B about 13 times to erase the name (the very first key press is ignored)
4. Move in the kana grid with the X buttons and type でばっぐ with A, then press 変換 (row 4, last column) twice to turn it into デバッグ, and A on 決定 in the grid (row 2, last column)
5. For the digit: press START to jump to the mode column, X3 to 英数, A, then X2 once, twice or three times (for 1, 2 or 3) and A
6. Press START, X1, X1 to reach the bottom 決定 and press A
7. Enter the other codes the same way if you want them (they can be entered one after another)
8. With デバッグ３: start any match (for example ONE NIGHT MATCH: X3 once on the title, A, then A through the set-up screens) and hold START+Y1

**What you should see:** An accepted code sends you back to the title screen (a wrong name goes on to the venue screen instead). With デバッグ３ on, holding START+Y1 in a match ends it at once with a WIN for player 1; without the code the same buttons only pause the match. With デバッグ１ on, a game monitor screen with match statistics appears after a MASTER OF RING show match; press A to page through it.

**How to leave:** The codes are kept in the save. To switch them off, erase the save: on the title go to OPTION (X3), A, X3 three times to バックアップ初期化, A, X4 to YES, A. This deletes the whole save, codes included.

<table>
<tr><td valign="top"><a href="images/fire-pro-wrestling-for-wonderswan/debug/password-debug1-typed.png"><img src="images/fire-pro-wrestling-for-wonderswan/debug/password-debug1-typed.png" width="224" alt="The promoter-name screen (興行名変更) with デバッグ1 typed."></a><br><sub>The promoter-name screen (興行名変更) with デバッグ1 typed.</sub></td><td valign="top"><a href="images/fire-pro-wrestling-for-wonderswan/debug/password-debug-2-typed.png"><img src="images/fire-pro-wrestling-for-wonderswan/debug/password-debug-2-typed.png" width="224" alt="The same screen with デバッグ2 typed."></a><br><sub>The same screen with デバッグ2 typed.</sub></td><td valign="top"><a href="images/fire-pro-wrestling-for-wonderswan/debug/password-debug-3-typed.png"><img src="images/fire-pro-wrestling-for-wonderswan/debug/password-debug-3-typed.png" width="224" alt="The same screen with デバッグ3 typed."></a><br><sub>The same screen with デバッグ3 typed.</sub></td></tr>
<tr><td valign="top"><a href="images/fire-pro-wrestling-for-wonderswan/debug/password-debug1-accepted-next-screen.png"><img src="images/fire-pro-wrestling-for-wonderswan/debug/password-debug1-accepted-next-screen.png" width="224" alt="After a debug name is accepted the game returns to the title screen."></a><br><sub>After a debug name is accepted the game returns to the title screen.</sub></td><td valign="top"><a href="images/fire-pro-wrestling-for-wonderswan/debug/debug-3-start-y1-instant-win.png"><img src="images/fire-pro-wrestling-for-wonderswan/debug/debug-3-start-y1-instant-win.png" width="224" alt="With デバッグ3 on, START then Y1 in a match gives an instant win."></a><br><sub>With デバッグ3 on, START then Y1 in a match gives an instant win.</sub></td><td valign="top"><a href="images/fire-pro-wrestling-for-wonderswan/debug/debug1-game-monitor-title.png"><img src="images/fire-pro-wrestling-for-wonderswan/debug/debug1-game-monitor-title.png" width="224" alt="With デバッグ1 on, the ゲームモニタ (game monitor) screen appears."></a><br><sub>With デバッグ1 on, the ゲームモニタ (game monitor) screen appears.</sub></td></tr>
<tr><td valign="top"><a href="images/fire-pro-wrestling-for-wonderswan/debug/debug1-game-monitor-special-moves.png"><img src="images/fire-pro-wrestling-for-wonderswan/debug/debug1-game-monitor-special-moves.png" width="224" alt="Game monitor page: 必殺技回数 (special-move count)."></a><br><sub>Game monitor page: 必殺技回数 (special-move count).</sub></td><td valign="top"><a href="images/fire-pro-wrestling-for-wonderswan/debug/debug1-game-monitor-matchmake-points.png"><img src="images/fire-pro-wrestling-for-wonderswan/debug/debug1-game-monitor-matchmake-points.png" width="224" alt="Game monitor page: マッチメイクポイント (matchmaking points)."></a><br><sub>Game monitor page: マッチメイクポイント (matchmaking points).</sub></td><td valign="top"><a href="images/fire-pro-wrestling-for-wonderswan/debug/fp-debug-3-instant-win.png"><img src="images/fire-pro-wrestling-for-wonderswan/debug/fp-debug-3-instant-win.png" width="224" alt="With デバッグ３ entered, holding START+Y1 in a match ends it at once: WIN for player 1"></a><br><sub>With デバッグ３ entered, holding START+Y1 in a match ends it at once: WIN for player 1</sub></td></tr>
<tr><td valign="top"><a href="images/fire-pro-wrestling-for-wonderswan/debug/fp-debug-3-control-pause.png"><img src="images/fire-pro-wrestling-for-wonderswan/debug/fp-debug-3-control-pause.png" width="224" alt="For comparison, without the code the same START+Y1 only pauses the match"></a><br><sub>For comparison, without the code the same START+Y1 only pauses the match</sub></td><td valign="top"><a href="images/fire-pro-wrestling-for-wonderswan/debug/fp-backup-clear-confirm.png"><img src="images/fire-pro-wrestling-for-wonderswan/debug/fp-backup-clear-confirm.png" width="224" alt="OPTION &gt; バックアップ初期化 asks for confirmation; YES erases the save and with it the debug codes"></a><br><sub>OPTION &gt; バックアップ初期化 asks for confirmation; YES erases the save and with it the debug codes</sub></td></tr>
</table>

### Music test

**Works on the unmodified game** (no patch needed) · Tested in an emulator.

An ordinary row on the game's Option screen, "ミュージックテスト", for listening to the game's music. The same screen also lists 試合中BGM, セミオート and バックアップ初期化.

**How to get there**:

1. Switch on the console; press START to skip the opening and START again at PUSH START BUTTON
2. Press X3 to step the mode shown under the logo until it reads OPTION, then press A
3. Press X3 to the ミュージックテスト row (second row)
4. Press X2 / X4 to change the track (shown by name: ブレイジング, トルネード, 真世鬼 ...) and A to play it

**What you should see:** The Option screen with the ミュージックテスト row showing the track name; A plays it.

**How to leave:** Press B: you return to the title mode list.

<table>
<tr><td valign="top"><a href="images/fire-pro-wrestling-for-wonderswan/debug/option-menu-music-test-retail.png"><img src="images/fire-pro-wrestling-for-wonderswan/debug/option-menu-music-test-retail.png" width="224" alt="The Option menu on the unmodified game, with ミュージックテスト (music test)."></a><br><sub>The Option menu on the unmodified game, with ミュージックテスト (music test).</sub></td><td valign="top"><a href="images/fire-pro-wrestling-for-wonderswan/debug/fp-music-test-track.png"><img src="images/fire-pro-wrestling-for-wonderswan/debug/fp-music-test-track.png" width="224" alt="Option screen: ミュージックテスト stepped with X2 to the track 真世鬼 and played with A"></a><br><sub>Option screen: ミュージックテスト stepped with X2 to the track 真世鬼 and played with A</sub></td></tr>
</table>

## Save data

**Detailed save map:** [Fire Pro Wrestling for WonderSwan save map](Fire-Pro-Wrestling-for-WonderSwan-Save-map): every field, where it sits and what it means.

The game's save code uses battery-backed SRAM on the cartridge.

No checksum over the save blocks was found.

**What the save holds:** 34 fields are mapped, including dyn_, dyn_1019e, dyn_101b, dyn_1062c, dyn_106b, dyn_106dc, dyn_131aa, dyn_131cc, dyn_131ee, dyn_132ba, dyn_132dc, dyn_132fe, dyn_1342b, dyn_1363b and more.

## Link play

Two players can play against each other with two consoles and a link cable.
Modes: 通信対戦, ファイヤーゲート.
Menu text: レスラーエディット/通信対戦/ファイヤーゲート; ケーブルを接続してＡボタンを押し.
Found in the game's link code and menus; not yet seen working.

## Controls

The game reads all eleven buttons (X1-X4, Y1-Y4, A, B and START). Its code checks X1, X2, X3, X4, A, B, START individually; Y1, Y2, Y3, Y4 are read but no individual check for them was found.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. Our emulator stopped early; results after that point are not available. Possible cause of the difference: interrupt timing. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **Code analysis:** our Ghidra analysis of this ROM currently identifies 290 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `015a` (held, 2 bytes), `0162` (just pressed, 2 bytes), `016a` (held, 2 bytes), `0172` (just pressed, 1 byte), `0173` (just pressed, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 4 MB (32 Mbit), Bandai 2001 mapper; SHA-1 `fbb745b016cc710ff6f82ec3091a181415d8de61`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/%E3%83%AF%E3%83%B3%E3%83%80%E3%83%BC%E3%82%B9%E3%83%AF%E3%83%B3%E3%81%AE%E3%82%B2%E3%83%BC%E3%83%A0%E3%82%BF%E3%82%A4%E3%83%88%E3%83%AB%E4%B8%80%E8%A6%A7) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games).

<details><summary>Text found in the ROM (17 strings: staff credits 11, debug messages 5, version 1)</summary>

| ROM offset | Text |
|---|---|
| 0x380694 | 通信エラーが発生しました |
| 0x391551 | デバッグ１ |
| 0x39155c | デバッグ２ |
| 0x391567 | デバッグ３ |
| 0x396a6d | ■メインプログラマー |
| 0x396a8d | ■アシスタントプログラマー |
| 0x396b08 | ■サウンド・ＳＥ |
| 0x396b9b | 株式会社六本木ＭＣ |
| 0x396bc3 | ～加賀テック株式会社～ |
| 0x396bf9 | ～株式会社バンダイ～ |
| 0x396c4c | ■プロデューサー |
| 0x396c68 | ■開発 |
| 0x396c6f | ヒューマン株式会社 |
| 0x396c82 | ■ 販売 |
| 0x396c8a | ナグザット／加賀テック株式会社 |
| 0x3d0218 | ミュージックテスト |
| 0x3f0102 | VERSION017 |

</details>
