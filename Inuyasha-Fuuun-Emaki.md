# Inuyasha: Fuuun Emaki

**Japanese title:** 犬夜叉 〜風雲絵巻〜（いぬやしゃ ふううんえまき）

<a href="images/inuyasha-fuuun-emaki/title-menus/f000600.png"><img src="images/inuyasha-fuuun-emaki/title-menus/f000600.png" width="224" alt="Inuyasha: Fuuun Emaki screenshot"></a>

**Inuyasha: Fuuun Emaki** (Japanese: 犬夜叉 〜風雲絵巻〜) is a WonderSwan Color game. **Release:** Japan: 27 July 2002. It was developed and published by Bandai. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `99d5bdde193685a1d09ea73bb79a54b4da82625d`).

**What's documented here:** developer test program that you can open with a patch from this page; a map of the save data; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Hidden features and debug menus](#hidden-features-and-debug-menus) · [Save data](#save-data) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/inuyasha-fuuun-emaki/opening/f000166.png"><img src="images/inuyasha-fuuun-emaki/opening/f000166.png" width="224" alt="Inuyasha: Fuuun Emaki screenshot"></a> <a href="images/inuyasha-fuuun-emaki/opening/f000346.png"><img src="images/inuyasha-fuuun-emaki/opening/f000346.png" width="224" alt="Inuyasha: Fuuun Emaki screenshot"></a> <a href="images/inuyasha-fuuun-emaki/title-menus/f000600.png"><img src="images/inuyasha-fuuun-emaki/title-menus/f000600.png" width="224" alt="Inuyasha: Fuuun Emaki screenshot"></a> <a href="images/inuyasha-fuuun-emaki/title-menus/f000884.png"><img src="images/inuyasha-fuuun-emaki/title-menus/f000884.png" width="224" alt="Inuyasha: Fuuun Emaki screenshot"></a> <a href="images/inuyasha-fuuun-emaki/title-menus/f001096.png"><img src="images/inuyasha-fuuun-emaki/title-menus/f001096.png" width="224" alt="Inuyasha: Fuuun Emaki screenshot"></a> <a href="images/inuyasha-fuuun-emaki/title-menus/f001194.png"><img src="images/inuyasha-fuuun-emaki/title-menus/f001194.png" width="224" alt="Inuyasha: Fuuun Emaki screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 17 pictures: [screenshot gallery](Inuyasha-Fuuun-Emaki-Screenshots).

## Hidden features and debug menus

This one needs a small [IPS patch](Glossary#ips-patch) to the game. Before patching, check that your copy is the same retail ROM the patches were made for: [CRC32](Glossary#crc32-and-sha-256) `3ff5791f`, SHA-256 `e4237ca54a45664e1915c5b353613d2f972610074b6a7078d434f8820c37a74b`. Then follow [How to apply a patch](How-to-apply-a-patch). Button names are explained in the [glossary](Glossary#buttons-x1-x4-y1-y4-a-b-start).

<table>
<tr><td><a href="#developer-test-program"><img src="images/inuyasha-fuuun-emaki/debug/test-program-menu.png" width="224" alt="Developer test program"><br><sub>Developer test program</sub></a></td></tr>
</table>

### Developer test program

**Needs a patch:** [download debug.ips](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/patches/inuyasha-fuuun-emaki/debug.ips) (50 bytes) · Tested in an emulator.

A complete developer test program left in the cartridge, dated 2002-06-24 on its screen. Its menu offers Graphic Test (a viewer for player, enemy and effect sprites and their animations), Sound Test, Normal Game Start (pick a field, enemy type, enemy, player character and team option, then fight that battle), Battle Game Start (a two-player link battle) and Exit, plus a DebugFlag value whose bits switch on slow, sound all off, 2p pad emu, invincible and max magic. The released game never starts it; the patch makes the console start it when START is held at power-on.

**How to get there** (with the patch applied):

1. Hold START while switching on (without START the normal game starts)
2. In the Test Program menu, X1 / X3 move the cursor and A runs a row
3. On the DebugFlag row, X4 / X2 change the value; the switched-on options are listed by name
4. For a battle, choose Normal Game Start, then pick the field, enemy type (zako or boss), enemy, player (Inu, Kouga, Kikyou, Sesshou or Naraku) and team option

**What you should see:** The green Test Program menu appears with the build date 2002-06-24 at the top. Normal Game Start ends in a battle with the chosen characters (HP shown as 99999999); Battle Game Start stops at a communication error when no second console is linked. Sound Test shows no screen of its own (A or START on it leaves the menu as it is; sound was not checked).

**How to leave:** A on Exit leaves the menu to a blank green screen that stays; switch the console off and on (without START) to play the normal game.

<table>
<tr><td valign="top"><a href="images/inuyasha-fuuun-emaki/debug/test-program-menu.png"><img src="images/inuyasha-fuuun-emaki/debug/test-program-menu.png" width="224" alt="The WonderSwan Color Test Program menu: Graphic Test, Sound Test, Normal Game Start, Battle Game Start, Exit and DebugFlag."></a><br><sub>The WonderSwan Color Test Program menu: Graphic Test, Sound Test, Normal Game Start, Battle Game Start, Exit and DebugFlag.</sub></td><td valign="top"><a href="images/inuyasha-fuuun-emaki/debug/debugflag-01-slow-soundoff.png"><img src="images/inuyasha-fuuun-emaki/debug/debugflag-01-slow-soundoff.png" width="224" alt="DebugFlag set to $01: slow mode and all sound off."></a><br><sub>DebugFlag set to $01: slow mode and all sound off.</sub></td><td valign="top"><a href="images/inuyasha-fuuun-emaki/debug/field-select.png"><img src="images/inuyasha-fuuun-emaki/debug/field-select.png" width="224" alt="Battle Game Start: the field number select list."></a><br><sub>Battle Game Start: the field number select list.</sub></td></tr>
<tr><td valign="top"><a href="images/inuyasha-fuuun-emaki/debug/enemy-select.png"><img src="images/inuyasha-fuuun-emaki/debug/enemy-select.png" width="224" alt="Then the enemy select list."></a><br><sub>Then the enemy select list.</sub></td><td valign="top"><a href="images/inuyasha-fuuun-emaki/debug/battle-started.png"><img src="images/inuyasha-fuuun-emaki/debug/battle-started.png" width="224" alt="The chosen battle starts (はじめ)."></a><br><sub>The chosen battle starts (はじめ).</sub></td><td valign="top"><a href="images/inuyasha-fuuun-emaki/debug/graphic-test-player-anim.png"><img src="images/inuyasha-fuuun-emaki/debug/graphic-test-player-anim.png" width="224" alt="Graphic Test: player, enemy and effect viewers."></a><br><sub>Graphic Test: player, enemy and effect viewers.</sub></td></tr>
<tr><td valign="top"><a href="images/inuyasha-fuuun-emaki/debug/battle-game-start-comm-error.png"><img src="images/inuyasha-fuuun-emaki/debug/battle-game-start-comm-error.png" width="224" alt="Battle Game Start without a link partner ends in a link error (通信エラーです)."></a><br><sub>Battle Game Start without a link partner ends in a link error (通信エラーです).</sub></td><td valign="top"><a href="images/inuyasha-fuuun-emaki/debug/ife-exit-blank.png"><img src="images/inuyasha-fuuun-emaki/debug/ife-exit-blank.png" width="224" alt="A on the Exit row leaves the Test Program to a blank green screen that stays"></a><br><sub>A on the Exit row leaves the Test Program to a blank green screen that stays</sub></td></tr>
</table>

## Save data


**Checksum:** It is a 16-bit sum of the saved words plus 0x17EF, stored at 0x503A; the flags word at 0x5000 only counts bits 0x30, and the word at 0x5038 plus the map-point word at +8 are excluded from the sum. It is written at 4000:834d and checked by the loader at 4000:869c; if the check fails, the game writes new-game values back (new-game block 0x1957, story save 0x588C). Verified by recomputing it over real saves made by playing.

Save code ([segment:offset](Glossary#addresses-c0002837-0x0500-0x32078a)): writes `4000:834d`; reads `4000:84f8`.

**What the save holds:** 30 fields are mapped, including working memory (low), map location, check value, char record +00 (x5), char record +06  +0D (x5), map point +08 (x40), working memory (mid), working memory (high, includes live copies).

**How to save and load:**

- This game keeps one save in the cartridge's battery-backed memory; there are no save slots.
- It saves at story points on the chapter map, where the game offers to save and writes it when you accept. In our play the save came while talking with the old man who appears when you press START on the chapter map.
- Starting a new game does not erase the save until the game saves again.
- To load: on the title screen choose 物語 (Story), then 続きから (Continue). With a save present the title menu also shows a third item, 百人抜き (Hundred-opponent mode).
- If the save is damaged, the game quietly resets it to new-game values.

**Save file made by playing** (a real save, made the normal way and checked by switching the game off and on): [cartridge SRAM (32,768 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/saves/inuyasha-fuuun-emaki/inuyasha-fuuun-emaki.sram). Load it as the game's save memory in your emulator or flash cart; it is a raw copy, the same size as the chip.

**Detailed map of the saved fields traced so far: [Inuyasha: Fuuun Emaki save map](Inuyasha-Fuuun-Emaki-Save-map)**

## Controls

The game reads all eleven buttons (X1-X4, Y1-Y4, A, B and START). Its code checks X1, X2, X3, X4, A, B, START individually; Y1, Y2, Y3, Y4 are read but no individual check for them was found.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. Possible cause of the difference: interrupt timing. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Save (EEPROM): SDK save library (standard build) (unlocks the cartridge save EEPROM for writing (write-enable); reads a word from the save EEPROM in the cartridge; writes a word to the save EEPROM in the cartridge).
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; starts playback of a sampled voice clip stored in a ROM bank; initialises/resets the sound system (clears all tracks, sets hardware defaults); stops sampled voice playback); sound driver data (volume lookup table plus eight vibrato patterns).
  - System: SDK boot code (shows the 'colour-only' warning screen when a WonderSwan Color game is started on a monochrome WonderSwan); graphics for the colour-only warning screen (tile set used by the monochrome fallback); graphics for the colour-only warning screen (the part shared by the older tile sets).

<details><summary>Library routines found in this ROM (11)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x3f08fe |
| sdk_sound_update_channel_mask | 0x3f08d2 |
| sdk_sound_start_banked_voice | 0x3f0b94 |
| sdk_sound_init | 0x3f0192 |
| sdk_sound_stop_voice | 0x3f0c11 |
| ws_eeprom_read_word | 0x348e0c |
| ws_eeprom_write_word | 0x348eb2 |
| ws_eeprom_write_unlock | 0x348db0 |
| sdk_ieep_registry_find | 0x348bae |
| sdk_ieep_registry_pick_slot | 0x348c70 |
| sdk_ieep_registry_update_rank | 0x348bd9 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 187 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `011a` (previous frame, 2 bytes), `011c` (held, 2 bytes), `011e` (just pressed, 2 bytes), `0120` (just released, 2 bytes), `0122` (auto-repeat, 2 bytes); bit values (hex): 1=Y2, 2=Y3, 4=Y4, 8=Y1, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **Code run from RAM:** the game copies code into RAM and runs it there (RAM 0x10000-0x10005).
- **ROM:** 4 MB (32 Mbit), Bandai 2001 mapper; SHA-1 `99d5bdde193685a1d09ea73bb79a54b4da82625d`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [3](https://gamefaqs.gamespot.com/wsc/582259-inuyasha-fuuun-emaki).

<details><summary>Text found in the ROM (2 strings: debug messages 2)</summary>

| ROM offset | Text |
|---|---|
| 0xfef70 | Graphic Test Program |
| 0xff826 | Test Program |

</details>
