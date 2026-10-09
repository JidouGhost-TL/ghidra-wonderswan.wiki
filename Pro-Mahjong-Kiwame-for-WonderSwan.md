# Pro Mahjong Kiwame for WonderSwan

**Japanese title:** プロ麻雀 極 for ワンダースワン（ぷろまーじゃん きわめ ふぉー わんだーすわん）

<a href="images/pro-mahjong-kiwame-for-wonderswan/title-menus/f000520.png"><img src="images/pro-mahjong-kiwame-for-wonderswan/title-menus/f000520.png" width="224" alt="Pro Mahjong Kiwame for WonderSwan screenshot"></a>

**Pro Mahjong Kiwame for WonderSwan** (Japanese: プロ麻雀 極 for ワンダースワン) is a WonderSwan game. **Release:** Japan: 7 October 1999. It was developed and published by Athena. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (8 KB). This page documents one cartridge version. **Version:** Japan, revision 1 ([retail ROM](Glossary#retail-rom) SHA-1 `32013a7a745a3aa2fd63cc9427c5e1f2635655ed`).

**What's documented here:** a map of the save data; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Save data](#save-data) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/pro-mahjong-kiwame-for-wonderswan/opening/f000700.png"><img src="images/pro-mahjong-kiwame-for-wonderswan/opening/f000700.png" width="224" alt="Pro Mahjong Kiwame for WonderSwan screenshot"></a> <a href="images/pro-mahjong-kiwame-for-wonderswan/opening/f001420.png"><img src="images/pro-mahjong-kiwame-for-wonderswan/opening/f001420.png" width="224" alt="Pro Mahjong Kiwame for WonderSwan screenshot"></a> <a href="images/pro-mahjong-kiwame-for-wonderswan/opening/f001600.png"><img src="images/pro-mahjong-kiwame-for-wonderswan/opening/f001600.png" width="224" alt="Pro Mahjong Kiwame for WonderSwan screenshot"></a> <a href="images/pro-mahjong-kiwame-for-wonderswan/opening/f002860.png"><img src="images/pro-mahjong-kiwame-for-wonderswan/opening/f002860.png" width="224" alt="Pro Mahjong Kiwame for WonderSwan screenshot"></a> <a href="images/pro-mahjong-kiwame-for-wonderswan/opening/f003554.png"><img src="images/pro-mahjong-kiwame-for-wonderswan/opening/f003554.png" width="224" alt="Pro Mahjong Kiwame for WonderSwan screenshot"></a> <a href="images/pro-mahjong-kiwame-for-wonderswan/opening/f004222.png"><img src="images/pro-mahjong-kiwame-for-wonderswan/opening/f004222.png" width="224" alt="Pro Mahjong Kiwame for WonderSwan screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 16 pictures: [screenshot gallery](Pro-Mahjong-Kiwame-for-WonderSwan-Screenshots).

## Save data


No checksum over the save blocks was found.

Save code ([segment:offset](Glossary#addresses-c0002837-0x0500-0x32078a)): writes `4000:a39a`, `6000:2e18`; reads not found.

**What the save holds:** 38 fields are mapped; their meanings are not named yet.

**Detailed map of the saved fields traced so far: [Pro Mahjong Kiwame for WonderSwan save map](Pro-Mahjong-Kiwame-for-WonderSwan-Save-map)**

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; starts playback of a sampled voice clip stored in a ROM bank; stops sampled voice playback); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (4)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x065c7c |
| sdk_sound_update_channel_mask | 0x065c50 |
| sdk_sound_start_banked_voice | 0x065f12 |
| sdk_sound_stop_voice | 0x065f8f |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 145 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `0118` (held, 2 bytes), `011a` (previous frame, 2 bytes), `011c` (just pressed, 2 bytes), `011e` (auto-repeat, 1 byte), `04da` (held, 1 byte), `04db` (pressed|other, 1 byte), `04dc` (held, 1 byte), `04dd` (pressed|other, 1 byte), `04de` (held, 1 byte), `04df` (pressed|other, 1 byte), `04e0` (held, 1 byte), `04e1` (pressed|other, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 1 MB (8 Mbit), Bandai 2001 mapper; SHA-1 `32013a7a745a3aa2fd63cc9427c5e1f2635655ed`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://www.arcade-history.com/?n=pro-mahjong-kiwame-for-wonderswan-model-swj-atn001&page=detail&id=86369) [3](https://www.wsx.wiki/game/pro-mahjong) [4](https://www.retrocollect.com/releases/16877/pro-mahjong-kiwame-for-wonderswan).
