# Alchemist Marie & Elie: Futari no Atelier

**Japanese title:** マリー&エリー 〜ふたりのアトリエ〜（まりー あんど えりー ふたりのあとりえ）

<a href="images/alchemist-marie-and-elie-futari-no-atelier/title-menus/f000502.png"><img src="images/alchemist-marie-and-elie-futari-no-atelier/title-menus/f000502.png" width="224" alt="Alchemist Marie & Elie: Futari no Atelier screenshot"></a>

**Alchemist Marie & Elie: Futari no Atelier** (Japanese: マリー&エリー 〜ふたりのアトリエ〜) is a WonderSwan Color game. **Release:** Japan: 25 October 2001. It was developed by Gust and published by Hearty Robin. The cartridge header declares battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `99d9d7f951ae589059f34e76aea7489ae4cd79f1`).

**What's documented here:** a sample save file and the full save format, with C structs and a parser; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Save data](#save-data) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/alchemist-marie-and-elie-futari-no-atelier/opening/f000074.png"><img src="images/alchemist-marie-and-elie-futari-no-atelier/opening/f000074.png" width="224" alt="Alchemist Marie & Elie: Futari no Atelier screenshot"></a> <a href="images/alchemist-marie-and-elie-futari-no-atelier/opening/f000228.png"><img src="images/alchemist-marie-and-elie-futari-no-atelier/opening/f000228.png" width="224" alt="Alchemist Marie & Elie: Futari no Atelier screenshot"></a> <a href="images/alchemist-marie-and-elie-futari-no-atelier/opening/f000416.png"><img src="images/alchemist-marie-and-elie-futari-no-atelier/opening/f000416.png" width="224" alt="Alchemist Marie & Elie: Futari no Atelier screenshot"></a> <a href="images/alchemist-marie-and-elie-futari-no-atelier/opening/f000588.png"><img src="images/alchemist-marie-and-elie-futari-no-atelier/opening/f000588.png" width="224" alt="Alchemist Marie & Elie: Futari no Atelier screenshot"></a> <a href="images/alchemist-marie-and-elie-futari-no-atelier/title-menus/f000502.png"><img src="images/alchemist-marie-and-elie-futari-no-atelier/title-menus/f000502.png" width="224" alt="Alchemist Marie & Elie: Futari no Atelier screenshot"></a> <a href="images/alchemist-marie-and-elie-futari-no-atelier/title-menus/f001208.png"><img src="images/alchemist-marie-and-elie-futari-no-atelier/title-menus/f001208.png" width="224" alt="Alchemist Marie & Elie: Futari no Atelier screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 31 pictures: [screenshot gallery](Alchemist-Marie-and-Elie-Futari-no-Atelier-Screenshots).

## Save data

**Detailed save map:** [Alchemist Marie & Elie: Futari no Atelier save map](Alchemist-Marie-and-Elie-Futari-no-Atelier-Save-map): every field, where it sits and what it means.

**Save format files:** [save.h](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/alchemist-marie-and-elie-futari-no-atelier/save.h) (C structs of the whole save, every field commented) and [parse_save.py](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/alchemist-marie-and-elie-futari-no-atelier/parse_save.py) (Python 3.11+, no dependencies: `python3 parse_save.py <save file>` prints every field as JSON and checks the checksums; `--fix <in> <out>` rewrites the checksums after an edit). Licence: MIT OR Apache-2.0.

**Sample save file:** [cartridge SRAM (32,768 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/saves/alchemist-marie-and-elie-futari-no-atelier/alchemist-marie-and-elie-futari-no-atelier.sram). A real save, made by playing the game the normal way and checked by switching the game off and on. Load it as the game's save memory in your emulator or flash cart; it is a raw copy, the same size as the chip.

**How to save and load:**

- Save from the workshop: open the command menu, choose System, then Save.
- Pick one of three slots (Data 1-3); a used slot asks for confirmation. Each slot shows the date, money and number of accepted requests.
- There is no automatic saving of game progress; only the shared extras/item-album record is updated by itself during play.
- To load: at power-on press A on the title picture; if a save exists the menu gains a Continue item with the cursor on it. You can also load from System, then Load.

The game's save code uses battery-backed SRAM on the cartridge.

Save blocks seen being loaded or saved (where they sit in save memory, and the [CPU address](Glossary#addresses-c0002837-0x0500-0x32078a) they are copied to):

- SRAM 0x57e8-0x57e9 (2 bytes) <-> RAM 0x38e
- SRAM 0x5b00-0x5f05 (1,030 bytes) <-> RAM 0xca00

**Checksum:** Each slot record carries an 8-bit wrapping sum of bytes 0x000-0x9A5 stored at 0x9A6, and the shared extras/album record uses the same sum over 0x000-0x403 stored at 0x404, followed by an unchecked constant 0x63 byte; both are written by c000:992d (sum core e000:14b8) and checked by c000:9960, which reports a missing "ME" magic, a bad sum, or OK. If copy A fails, the game tries copy B, then copy C, then a byte-wise majority vote across all three (c000:9e3e for slots, c000:a0b0 for the global record); bytes with no majority are erased, and a slot with no magic anywhere is simply treated as empty rather than corrupt.

**What the save holds:** 50 fields are mapped, including slots copy A, slots copy B, slots copy C, slot magic, char mp max, char carried items, slot money, slot accepted requests, slot event flags, slot days left, slot request count, slot checksum, slot end marker, slot2 copy A and more.

**Prepared calendar setting:** On a prepared copy of the first save slot, setting the days-left value to 720 in all three saved copies and updating their checksums made the slot list show year 1, month 1, day 30. Leaving the checksums unchanged made the save unavailable.
This checks one prepared value on the slot-list screen. It does not test ordinary day-by-day progression, the ends of the date range, or every slot. The edited save is not included.

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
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

- **Code analysis:** work in progress; 177 functions identified so far. How much of the game's code that covers is not known yet.
- **Button state in RAM:** `0312` (just pressed, 1 byte), `0313` (just pressed, 1 byte), `0314` (held, 1 byte), `0315` (held, 1 byte), `0316` (auto-repeat, 1 byte), `0317` (auto-repeat, 1 byte), `0ef8` (held, 2 bytes), `0efa` (just pressed, 2 bytes), `0efc` (held, 2 bytes), `0efe` (auto-repeat, 2 bytes); bit values (hex): 2=START, 4=A, 8=B, 10=X1, 20=X2, 40=X3, 80=X4.
- **ROM:** 4 MiB (32 Mbit), Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `99d9d7f951ae589059f34e76aea7489ae4cd79f1`.
- **Sources** for the release date and developer: [1](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [2](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [3](https://gamefaqs.gamespot.com/wsc/581506-alchemist-marie-and-elie-futari-no-atelier/data) [4](https://atelier.fandom.com/wiki/Marie_%26_Elie:_Two_People%27s_Atelier) [5](http://www.mobygames.com/game/21547/alchemist-marie-elie-futari-no-atelier/credits/).
