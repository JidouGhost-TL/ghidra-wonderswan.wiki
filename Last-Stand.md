# Last Stand

**Japanese title:** LAST STAND ラストスタンド（らすと すたんど） *(from one source; not confirmed by a second)*

<a href="images/last-stand/title-menus/f000948.png"><img src="images/last-stand/title-menus/f000948.png" width="224" alt="Last Stand screenshot"></a>

**Last Stand** (Japanese: LAST STAND ラストスタンド) is a WonderSwan game. **Release:** Japan: 27 May 1999. It was developed by Soft Machine and published by Bandai. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `d524da01f2bfad92c2fa080950229955a3030ef2`).

**What's documented here:** developer settings menu (デバッグ設定), sound test (サウンドテスト) that you can open with a patch from this page; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Hidden features and debug menus](#hidden-features-and-debug-menus) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/last-stand/opening/f000066.png"><img src="images/last-stand/opening/f000066.png" width="224" alt="Last Stand screenshot"></a> <a href="images/last-stand/opening/f001620.png"><img src="images/last-stand/opening/f001620.png" width="224" alt="Last Stand screenshot"></a> <a href="images/last-stand/opening/f003380.png"><img src="images/last-stand/opening/f003380.png" width="224" alt="Last Stand screenshot"></a> <a href="images/last-stand/opening/f004586.png"><img src="images/last-stand/opening/f004586.png" width="224" alt="Last Stand screenshot"></a> <a href="images/last-stand/opening/f005830.png"><img src="images/last-stand/opening/f005830.png" width="224" alt="Last Stand screenshot"></a> <a href="images/last-stand/opening/f006996.png"><img src="images/last-stand/opening/f006996.png" width="224" alt="Last Stand screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 25 pictures: [screenshot gallery](Last-Stand-Screenshots).

## Hidden features and debug menus

These need a small [IPS patch](Glossary#ips-patch) to the game. Before patching, check that your copy is the same retail ROM the patches were made for: [CRC32](Glossary#crc32-and-sha-256) `cccaf8a1`, SHA-256 `f351e3b8dcf8d7f22484c205f076628d89fce16dca5162e0f84d728e821a02c1`. Then follow [How to apply a patch](How-to-apply-a-patch). Button names are explained in the [glossary](Glossary#buttons-x1-x4-y1-y4-a-b-start).

<table>
<tr><td><a href="#developer-settings-menu-デバッグ設定"><img src="images/last-stand/debug/ls-debug-settings.png" width="224" alt="Developer settings menu (デバッグ設定)"><br><sub>Developer settings menu (デバッグ設定)</sub></a></td><td><a href="#sound-test-サウンドテスト"><img src="images/last-stand/debug/ls-sound-test-1.png" width="224" alt="Sound test (サウンドテスト)"><br><sub>Sound test (サウンドテスト)</sub></a></td></tr>
</table>

### Developer settings menu (デバッグ設定)

**Needs a patch:** [download debug-script.ips](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/patches/last-stand/debug-script.ips) (14 bytes) · Tested in an emulator.

A developer settings menu titled デバッグ設定 with the rows 設定おわり (done), シナリオ開始章 (starting chapter: chapters ① to ⑦, ラストバトルから or エンディング), てきのつよさ (enemy strength: ふつう or よわい), おんがく (music: ならす or ならさない) and サウンドテスト. The menu is still in the game but never shown; the patch (1 byte) makes the game start it instead of the title at every power-on.

**How to get there** (with the patch applied):

1. Switch on the console: デバッグ設定 appears at once with the cursor on 設定おわり
2. Press X1/X3 to choose a row and A to open it: シナリオ開始章 (one row down) picks the starting chapter, てきのつよさ (two down) the enemy strength, おんがく (three down) music on or off, サウンドテスト (four down) the sound test
3. Pick a choice with X1/X3 and A; the menu comes back with the cursor on 設定おわり

**What you should see:** The デバッグ設定 menu with its five rows over the game's background picture; each row opens its own list.

**How to leave:** Press A on 設定おわり: the menu closes and the game starts with the story intro.

<table>
<tr><td valign="top"><a href="images/last-stand/debug/ls-debug-settings.png"><img src="images/last-stand/debug/ls-debug-settings.png" width="224" alt="デバッグ設定 at power-on: 設定おわり, シナリオ開始章, てきのつよさ, おんがく, サウンドテスト"></a><br><sub>デバッグ設定 at power-on: 設定おわり, シナリオ開始章, てきのつよさ, おんがく, サウンドテスト</sub></td><td valign="top"><a href="images/last-stand/debug/ls-start-chapter.png"><img src="images/last-stand/debug/ls-start-chapter.png" width="224" alt="シナリオ開始章: starting chapter list (1章から ... 7章から, ラストバトルから)"></a><br><sub>シナリオ開始章: starting chapter list (1章から ... 7章から, ラストバトルから)</sub></td><td valign="top"><a href="images/last-stand/debug/ls-enemy-strength.png"><img src="images/last-stand/debug/ls-enemy-strength.png" width="224" alt="てきのつよさ: enemy strength (ふつう / よわい)"></a><br><sub>てきのつよさ: enemy strength (ふつう / よわい)</sub></td></tr>
<tr><td valign="top"><a href="images/last-stand/debug/ls-music.png"><img src="images/last-stand/debug/ls-music.png" width="224" alt="おんがく: music on or off (ならす / ならさない)"></a><br><sub>おんがく: music on or off (ならす / ならさない)</sub></td><td valign="top"><a href="images/last-stand/debug/ls-settings-end.png"><img src="images/last-stand/debug/ls-settings-end.png" width="224" alt="A on 設定おわり closes the menu and the story intro starts"></a><br><sub>A on 設定おわり closes the menu and the story intro starts</sub></td></tr>
</table>

### Sound test (サウンドテスト)

**Needs a patch:** [download debug-script.ips](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/patches/last-stand/debug-script.ips) (14 bytes) · Tested in an emulator.

The サウンドテスト item of the developer settings menu lists the game's music by name over five pages (タイトル, オープニング, ロワ城 and more, then numbered entries 201-209), followed by sound-effect pages (SE00 with +0 to +4, SE05 with +5 to +9, and so on). 次のページ moves to the next page.

**How to get there** (with the patch applied):

1. Switch on the console: デバッグ設定 appears
2. Press X3 four times to サウンドテスト and press A
3. Press X1/X3 to pick a track and A to play it (the cursor then jumps back to 次のページ)
4. Press A on 次のページ for the next page

**What you should see:** サウンドテスト1 lists track names; choosing one plays it.

**How to leave:** No way back to the settings menu was found: switch the console off.

<table>
<tr><td valign="top"><a href="images/last-stand/debug/ls-sound-test-1.png"><img src="images/last-stand/debug/ls-sound-test-1.png" width="224" alt="サウンドテスト1: 次のページ, タイトル, オープニング, ロワ城, はいきょ, とりで, じょうさいとし, クラーヌ"></a><br><sub>サウンドテスト1: 次のページ, タイトル, オープニング, ロワ城, はいきょ, とりで, じょうさいとし, クラーヌ</sub></td><td valign="top"><a href="images/last-stand/debug/ls-sound-test-2.png"><img src="images/last-stand/debug/ls-sound-test-2.png" width="224" alt="サウンドテスト2 after A on 次のページ"></a><br><sub>サウンドテスト2 after A on 次のページ</sub></td><td valign="top"><a href="images/last-stand/debug/ls-sound-test-3.png"><img src="images/last-stand/debug/ls-sound-test-3.png" width="224" alt="サウンドテスト3, ending with エンディング"></a><br><sub>サウンドテスト3, ending with エンディング</sub></td></tr>
<tr><td valign="top"><a href="images/last-stand/debug/ls-sound-test-4.png"><img src="images/last-stand/debug/ls-sound-test-4.png" width="224" alt="サウンドテスト4: numbered entries 201-206"></a><br><sub>サウンドテスト4: numbered entries 201-206</sub></td><td valign="top"><a href="images/last-stand/debug/ls-sound-test-5.png"><img src="images/last-stand/debug/ls-sound-test-5.png" width="224" alt="サウンドテスト5: numbered entries 207-209"></a><br><sub>サウンドテスト5: numbered entries 207-209</sub></td><td valign="top"><a href="images/last-stand/debug/ls-se-test-1.png"><img src="images/last-stand/debug/ls-se-test-1.png" width="224" alt="The first sound-effect page (+0 to +4)"></a><br><sub>The first sound-effect page (+0 to +4)</sub></td></tr>
<tr><td valign="top"><a href="images/last-stand/debug/ls-se-test-2.png"><img src="images/last-stand/debug/ls-se-test-2.png" width="224" alt="The next sound-effect page (+5 to +9)"></a><br><sub>The next sound-effect page (+5 to +9)</sub></td></tr>
</table>

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; starts playback of a sampled voice clip stored in a ROM bank; initialises/resets the sound system (clears all tracks, sets hardware defaults); stops sampled voice playback); sound driver data (volume lookup table plus eight vibrato patterns).
- **Code analysis:** our Ghidra analysis of this ROM currently identifies 1 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **ROM:** 2 MB (16 Mbit), Bandai 2001 mapper; SHA-1 `d524da01f2bfad92c2fa080950229955a3030ef2`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games) [3](https://gamefaqs.gamespot.com/company/78715-).

<details><summary>Text found in the ROM (17 strings: staff credits 10, debug messages 7)</summary>

| ROM offset | Text |
|---|---|
| 0x180f25 | デバッグ設定 |
| 0x180f7f | サウンドテスト |
| 0x181280 | サウンドテスト① |
| 0x181351 | サウンドテスト② |
| 0x181403 | サウンドテスト③ |
| 0x1814bb | サウンドテスト④ |
| 0x18156d | サウンドテスト⑤ |
| 0x1a6a27 | スタッフ |
| 0x1a6a56 | プロデューサー |
| 0x1a6aa1 | ディレクター |
| 0x1a6bbe | グラフィック |
| 0x1a6bd8 | 和田　ひろみ |
| 0x1a6c39 | サウンド |
| 0x1a6c98 | スタジオスタット |
| 0x1a6ccd | キャラクターデザイン |
| 0x1a6ce7 | モンスターデザイン |
| 0x1a6cff | シナリオアドバイザー |

</details>
