# Bakusou Dekotora Densetsu for WonderSwan

**Japanese title:** 爆走デコトラ伝説 for ワンダースワン（ばくそうでことらでんせつ ふぉー わんだーすわん）

<a href="images/bakusou-dekotora-densetsu-for-wonderswan/title-menus/f000528.png"><img src="images/bakusou-dekotora-densetsu-for-wonderswan/title-menus/f000528.png" width="224" alt="Bakusou Dekotora Densetsu for WonderSwan screenshot"></a>

**Bakusou Dekotora Densetsu for WonderSwan** (Japanese: 爆走デコトラ伝説 for ワンダースワン) is a WonderSwan game. **Release:** Japan: 29 December 1999. It was developed by KID and published by Kaga Tech. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (8 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `821bb81917445b63ac663c706ab4ce27de28543f`).

**What's documented here:** a map of the save data; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Save data](#save-data) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/bakusou-dekotora-densetsu-for-wonderswan/opening/f000002.png"><img src="images/bakusou-dekotora-densetsu-for-wonderswan/opening/f000002.png" width="224" alt="Bakusou Dekotora Densetsu for WonderSwan screenshot"></a> <a href="images/bakusou-dekotora-densetsu-for-wonderswan/opening/f000054.png"><img src="images/bakusou-dekotora-densetsu-for-wonderswan/opening/f000054.png" width="224" alt="Bakusou Dekotora Densetsu for WonderSwan screenshot"></a> <a href="images/bakusou-dekotora-densetsu-for-wonderswan/opening/f000228.png"><img src="images/bakusou-dekotora-densetsu-for-wonderswan/opening/f000228.png" width="224" alt="Bakusou Dekotora Densetsu for WonderSwan screenshot"></a> <a href="images/bakusou-dekotora-densetsu-for-wonderswan/opening/f000408.png"><img src="images/bakusou-dekotora-densetsu-for-wonderswan/opening/f000408.png" width="224" alt="Bakusou Dekotora Densetsu for WonderSwan screenshot"></a> <a href="images/bakusou-dekotora-densetsu-for-wonderswan/title-menus/f000528.png"><img src="images/bakusou-dekotora-densetsu-for-wonderswan/title-menus/f000528.png" width="224" alt="Bakusou Dekotora Densetsu for WonderSwan screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 8 pictures: [screenshot gallery](Bakusou-Dekotora-Densetsu-for-WonderSwan-Screenshots).

## Save data


Save blocks seen being loaded or saved (where they sit in save memory, and the [RAM address](Glossary#addresses-c0002837-0x0500-0x32078a) they are copied to):

- SRAM 0x8-0xa7 (160 bytes) <-> RAM 0x03e0

**Checksum:** It is a 16-bit sum of the 80 little-endian words at 0x08-0xa7, stored little-endian at 0xa8, written at 2000:06dd and checked by the loader at 2000:0794. Verified by recomputing it over real saves made by playing.

**What the save holds:** 33 fields are mapped, including signature, current town, destination town, money (BP), player name, truck name, auto-save setting, checksum.

**How to save and load:**

- One save file on the cartridge.
- To save: on the hub screen choose 日報 (daily report), then セーブ (Save).
- The same screen has an auto-save switch (オートセーブ ON/OFF); the game also saves by itself right after you name your truck, and after a delivery run.
- To load: at the title press START, pick 全国制覇へ, then つづきからはじめる (Continue).
- If the save is missing or damaged, Continue shows セーブデーターがありません (no save data).

**Save file made by playing** (a real save, made the normal way and checked by switching the game off and on): [cartridge SRAM (32,768 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/saves/bakusou-dekotora-densetsu-for-wonderswan/bakusou-dekotora-densetsu-for-wonderswan.sram). Load it as the game's save memory in your emulator or flash cart; it is a raw copy, the same size as the chip.

**Detailed map of the saved fields traced so far: [Bakusou Dekotora Densetsu for WonderSwan save map](Bakusou-Dekotora-Densetsu-for-WonderSwan-Save-map)**

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. Possible cause of the difference: interrupt timing. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; initialises/resets the sound system (clears all tracks, sets hardware defaults)); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (3)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x1e8855 |
| sdk_sound_update_channel_mask | 0x1e8829 |
| sdk_sound_init | 0x1e816f |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 155 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **ROM:** 2 MB (16 Mbit), Bandai 2001 mapper; SHA-1 `821bb81917445b63ac663c706ab4ce27de28543f`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games) [3](https://gamefaqs.gamespot.com/wonderswan/576658-bakusou-dekotora-densetsu-for-wonderswan/data) [4](https://gamefaqs.gamespot.com/wonderswan/918386-wonderswan/faqs/5959) [5](https://www.gamespot.com/articles/wonderswan-hangs-in-there/1100-2460522/) [6](https://gamefaqs.gamespot.com/gbc/578107-bakusou-dekotora-densetsu-gb).

<details><summary>Text found in the ROM (11 strings: staff credits 10, other 1)</summary>

| ROM offset | Text |
|---|---|
| 0x51ab4 | FOR WONDERSWAN |
| 0x51acb | せいさくスタッフ |
| 0x51ba2 | プロデューサー |
| 0x51c48 | ゲーム デザイン |
| 0x51c5c | イベントせいさく |
| 0x51cdf | プログラム |
| 0x51d3f | グラフィック デザイン |
| 0x51e41 | サウンド エフェクト |
| 0x5201b | かいはつ |
| 0x520cf | ヒューマン |
| 0x5213a | はつばい はんばいもと |

</details>
