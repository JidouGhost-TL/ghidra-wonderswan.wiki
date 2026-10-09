# Alchemist Marie & Elie: Futari no Atelier

**Japanese title:** マリー&エリー 〜ふたりのアトリエ〜（まりー あんど えりー ふたりのあとりえ）

<a href="images/alchemist-marie-and-elie-futari-no-atelier/title-menus/f000502.png"><img src="images/alchemist-marie-and-elie-futari-no-atelier/title-menus/f000502.png" width="224" alt="Alchemist Marie & Elie: Futari no Atelier screenshot"></a>

**Alchemist Marie & Elie: Futari no Atelier** (Japanese: マリー&エリー 〜ふたりのアトリエ〜) is a WonderSwan Color game. **Release:** Japan: 25 October 2001. It was developed by Gust and published by Hearty Robin. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `99d9d7f951ae589059f34e76aea7489ae4cd79f1`).

**What's documented here:** a map of the save data; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Save data](#save-data) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/alchemist-marie-and-elie-futari-no-atelier/opening/f000074.png"><img src="images/alchemist-marie-and-elie-futari-no-atelier/opening/f000074.png" width="224" alt="Alchemist Marie & Elie: Futari no Atelier screenshot"></a> <a href="images/alchemist-marie-and-elie-futari-no-atelier/opening/f000228.png"><img src="images/alchemist-marie-and-elie-futari-no-atelier/opening/f000228.png" width="224" alt="Alchemist Marie & Elie: Futari no Atelier screenshot"></a> <a href="images/alchemist-marie-and-elie-futari-no-atelier/opening/f000416.png"><img src="images/alchemist-marie-and-elie-futari-no-atelier/opening/f000416.png" width="224" alt="Alchemist Marie & Elie: Futari no Atelier screenshot"></a> <a href="images/alchemist-marie-and-elie-futari-no-atelier/opening/f000588.png"><img src="images/alchemist-marie-and-elie-futari-no-atelier/opening/f000588.png" width="224" alt="Alchemist Marie & Elie: Futari no Atelier screenshot"></a> <a href="images/alchemist-marie-and-elie-futari-no-atelier/title-menus/f000502.png"><img src="images/alchemist-marie-and-elie-futari-no-atelier/title-menus/f000502.png" width="224" alt="Alchemist Marie & Elie: Futari no Atelier screenshot"></a> <a href="images/alchemist-marie-and-elie-futari-no-atelier/title-menus/f001208.png"><img src="images/alchemist-marie-and-elie-futari-no-atelier/title-menus/f001208.png" width="224" alt="Alchemist Marie & Elie: Futari no Atelier screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 11 pictures: [screenshot gallery](Alchemist-Marie-and-Elie-Futari-no-Atelier-Screenshots).

## Save data


Save blocks seen being loaded or saved (where they sit in save memory, and the [RAM address](Glossary#addresses-c0002837-0x0500-0x32078a) they are copied to):

- SRAM 0x57e8-0x57e9 (2 bytes) <-> RAM 0x038e
- SRAM 0x5b00-0x5f05 (1,030 bytes) <-> RAM 0xca00

**Checksum:** An 8-bit sum of record bytes 0x000-0x9A5 is stored at 0x9A6, followed by a constant byte 0x63 that the reader never checks. It is written by code at c000:992d and checked at c000:9960, and the global record uses the same scheme over 0x000-0x403. Verified by recomputing it over real saves made by playing, matching in all 3 copies.

**What the save holds:** 49 fields are mapped, including slots copy A, slots copy B, slots copy C, slot magic, char mp, char carried items, slot money, slot accepted requests, slot event flags, slot days left, slot request count, slot checksum, slot end marker, slot2 copy A and more.

**How to save and load:**

- Save from the workshop: open the command menu (アイテム / 調合 / 装備 / ステータス / スケジュール / システム), choose システム, then セーブ.
- Pick one of three slots (データ1-3); a used slot asks for confirmation. The slot shows year, month, day, money and the number of accepted requests.
- There is no automatic save of your game progress; only the extras/item album record is updated by itself during play.
- To load: at power-on press A on the title picture; the menu gains a continue item with the cursor on it; choose the slot. You can also load from システム → ロード.

**Save file made by playing** (a real save, made the normal way and checked by switching the game off and on): [cartridge SRAM (32,768 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/saves/alchemist-marie-and-elie-futari-no-atelier/alchemist-marie-and-elie-futari-no-atelier.sram). Load it as the game's save memory in your emulator or flash cart; it is a raw copy, the same size as the chip.

**Detailed map of the saved fields traced so far: [Alchemist Marie & Elie: Futari no Atelier save map](Alchemist-Marie-and-Elie-Futari-no-Atelier-Save-map)**

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; starts playback of a sampled voice clip stored in a ROM bank; initialises/resets the sound system (clears all tracks, sets hardware defaults); stops sampled voice playback); sound driver data (volume lookup table plus eight vibrato patterns).
  - System: SDK boot code (shows the 'colour-only' warning screen when a WonderSwan Color game is started on a monochrome WonderSwan); graphics for the colour-only warning screen (tile set used by the monochrome fallback); graphics for the colour-only warning screen (the part shared by the older tile sets).

<details><summary>Library routines found in this ROM (6)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x3a67aa |
| sdk_sound_update_channel_mask | 0x3a677e |
| sdk_sound_start_banked_voice | 0x3a6a40 |
| sdk_sound_init | 0x3a6022 |
| sdk_sound_stop_voice | 0x3a6abd |
| sdk_display_mono_fallback | 0x3e0360 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 177 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `0312` (just pressed, 1 byte), `0313` (just pressed, 1 byte), `0314` (held, 1 byte), `0315` (held, 1 byte), `0316` (auto-repeat, 1 byte), `0317` (auto-repeat, 1 byte), `0ef8` (held, 2 bytes), `0efa` (just pressed, 2 bytes), `0efc` (held, 2 bytes), `0efe` (auto-repeat, 2 bytes); bit values (hex): 2=START, 4=A, 8=B, 10=X1, 20=X2, 40=X3, 80=X4.
- **ROM:** 4 MB (32 Mbit), Bandai 2001 mapper; SHA-1 `99d9d7f951ae589059f34e76aea7489ae4cd79f1`.
- **Sources** for the release date and developer: [1](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [2](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [3](https://gamefaqs.gamespot.com/wsc/581506-alchemist-marie-and-elie-futari-no-atelier/data) [4](https://atelier.fandom.com/wiki/Marie_%26_Elie:_Two_People%27s_Atelier) [5](http://www.mobygames.com/game/21547/alchemist-marie-elie-futari-no-atelier/credits/).
