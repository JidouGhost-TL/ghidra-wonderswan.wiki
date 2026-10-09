# SD Gundam: Operation U.C.

**Japanese title:** SDガンダム オペレーションU.C.（えすでぃーがんだむ おぺれーしょん ゆーしー）

<a href="images/sd-gundam-operation-u-c/title-menus/f000092.png"><img src="images/sd-gundam-operation-u-c/title-menus/f000092.png" width="224" alt="SD Gundam: Operation U.C. screenshot"></a>

**SD Gundam: Operation U.C.** (Japanese: SDガンダム オペレーションU.C.) is a WonderSwan Color game. **Release:** Japan: 16 February 2002. It was developed by Tom Create and published by Bandai. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `152c4d63b1b17f2c717a43efc75d718b614f9ddc`).

**What's documented here:** save clear button combo that work on the unmodified game; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Hidden features and debug menus](#hidden-features-and-debug-menus) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/sd-gundam-operation-u-c/title-menus/f000092.png"><img src="images/sd-gundam-operation-u-c/title-menus/f000092.png" width="224" alt="SD Gundam: Operation U.C. screenshot"></a> <a href="images/sd-gundam-operation-u-c/title-menus/f000356.png"><img src="images/sd-gundam-operation-u-c/title-menus/f000356.png" width="224" alt="SD Gundam: Operation U.C. screenshot"></a> <a href="images/sd-gundam-operation-u-c/title-menus/f000450.png"><img src="images/sd-gundam-operation-u-c/title-menus/f000450.png" width="224" alt="SD Gundam: Operation U.C. screenshot"></a> <a href="images/sd-gundam-operation-u-c/title-menus/f000548.png"><img src="images/sd-gundam-operation-u-c/title-menus/f000548.png" width="224" alt="SD Gundam: Operation U.C. screenshot"></a> <a href="images/sd-gundam-operation-u-c/title-menus/f001016.png"><img src="images/sd-gundam-operation-u-c/title-menus/f001016.png" width="224" alt="SD Gundam: Operation U.C. screenshot"></a> <a href="images/sd-gundam-operation-u-c/title-menus/f001484.png"><img src="images/sd-gundam-operation-u-c/title-menus/f001484.png" width="224" alt="SD Gundam: Operation U.C. screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 8 pictures: [screenshot gallery](SD-Gundam-Operation-U-C-Screenshots).

## Hidden features and debug menus

Some of these need a small [IPS patch](Glossary#ips-patch) to the game. Before patching, check that your copy is the same retail ROM the patches were made for: [CRC32](Glossary#crc32-and-sha-256) `f0acda5c`, SHA-256 `23111bd79a8d39ebffe5a925da5db5865ecb6c53dca851d367aefe1b0e52e969`. Then follow [How to apply a patch](How-to-apply-a-patch). Button names are explained in the [glossary](Glossary#buttons-x1-x4-y1-y4-a-b-start).

<table>
<tr><td><a href="#save-clear-button-combo"><img src="images/sd-gundam-operation-u-c/debug/sduc-after-clear.png" width="224" alt="Save clear button combo"><br><sub>Save clear button combo</sub></a></td></tr>
</table>

### Save clear button combo

**Hidden in the unmodified game** (no patch needed) · Tested in an emulator.

A hidden start-up button combination that runs the game's own save-reset routine and erases two of the save records (other saved data is left alone). It works on the unmodified game; there is no menu or message, so nothing on screen shows that it worked. In our emulator test the two records were blank afterwards (checked in the save memory, not on screen). An optional patch makes the game clear these records on every power-on, so do not use it with a save you want to keep.

**How to get there**:

1. Hold X1+X2+Y1+Y4
2. Switch on the console and keep them held for about three seconds

**What you should see:** The normal title screen (PUSH START) appears, as after any power-on; the two erased save records are blank afterwards.

**How to leave:** Nothing to leave; the game continues to the title screen.

<table>
<tr><td valign="top"><a href="images/sd-gundam-operation-u-c/debug/sduc-after-clear.png"><img src="images/sd-gundam-operation-u-c/debug/sduc-after-clear.png" width="224" alt="The title screen after the save-clear button combination; the clear itself shows nothing on screen."></a><br><sub>The title screen after the save-clear button combination; the clear itself shows nothing on screen.</sub></td></tr>
</table>

## Controls

The game reads all eleven buttons (X1-X4, Y1-Y4, A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; starts playback of a sampled voice clip stored in a ROM bank; initialises/resets the sound system (clears all tracks, sets hardware defaults); stops sampled voice playback); sound driver data (volume lookup table plus eight vibrato patterns).
  - System: SDK boot code (shows the 'colour-only' warning screen when a WonderSwan Color game is started on a monochrome WonderSwan); graphics for the colour-only warning screen (tile set used by the monochrome fallback); graphics for the colour-only warning screen (the part shared by the older tile sets).

<details><summary>Library routines found in this ROM (5)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x1e078d |
| sdk_sound_update_channel_mask | 0x1e0761 |
| sdk_sound_start_banked_voice | 0x1e0a23 |
| sdk_sound_init | 0x1e0022 |
| sdk_sound_stop_voice | 0x1e0aa0 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 9 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `0048` (held, 2 bytes), `004a` (just pressed, 2 bytes), `004c` (previous frame, 2 bytes), `0054` (auto-repeat, 2 bytes); bit values (hex): 1=X1, 2=X2, 4=X3, 8=X4, 20=START, 40=A, 80=B, 100=Y1, 200=Y2, 400=Y3, 800=Y4.
- **ROM:** 2 MB (16 Mbit), Bandai 2001 mapper; SHA-1 `152c4d63b1b17f2c717a43efc75d718b614f9ddc`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games).

<details><summary>Text found in the ROM (18 strings: staff credits 18)</summary>

| ROM offset | Text |
|---|---|
| 0x12add9 | sProducer |
| 0x12ae04 | sDirector |
| 0x12af06 | sSound Designer |
| 0x12af43 | sSupervisor |
| 0x12afae | SOTSU AGENCY CO.,LTD |
| 0x12afce | SUNRISE INC. |
| 0x12afe6 | COMIC BOMBOM |
| 0x12afff | TOM CREATE |
| 0x12b016 | ARTPRESTO |
| 0x12b041 | BANDAI Vide Game Dept |
| 0x12b05a | BANDAI Vending |
| 0x12b089 | BANDAI Character Toy Dept |
| 0x12b104 | POLE TO WIN |
| 0x12b11a | Studio STAT |
| 0x12b16d | for SUNRISE INC. |
| 0x12b2d2 | for COMIC BOMBOM |
| 0x12b300 | BANDAI SWAN Projects Dept |
| 0x12b31c | development&promotion team2 |

</details>
