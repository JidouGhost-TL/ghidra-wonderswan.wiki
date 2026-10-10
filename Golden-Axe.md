# Golden Axe

**Japanese title:** ゴールデンアックス（ごーるでんあっくす）

<a href="images/golden-axe/title-menus/f000444.png"><img src="images/golden-axe/title-menus/f000444.png" width="224" alt="Golden Axe screenshot"></a>

**Golden Axe** (Japanese: ゴールデンアックス) is a WonderSwan Color game. **Release:** Japan: 28 February 2002. It was probably developed and published by Bandai. It saves to [EEPROM](Glossary#eeprom) on the cartridge (128 bytes). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `87661841ca63e99b04c0f6dc4ba3454c897e0c6d`).

**What's documented here:** hidden stage select that you can open with a patch from this page; sound test (Option menu) that work on the unmodified game; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Hidden features and debug menus](#hidden-features-and-debug-menus) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/golden-axe/opening/f000624.png"><img src="images/golden-axe/opening/f000624.png" width="224" alt="Golden Axe screenshot"></a> <a href="images/golden-axe/opening/f001344.png"><img src="images/golden-axe/opening/f001344.png" width="224" alt="Golden Axe screenshot"></a> <a href="images/golden-axe/opening/f001704.png"><img src="images/golden-axe/opening/f001704.png" width="224" alt="Golden Axe screenshot"></a> <a href="images/golden-axe/opening/f002244.png"><img src="images/golden-axe/opening/f002244.png" width="224" alt="Golden Axe screenshot"></a> <a href="images/golden-axe/opening/f002558.png"><img src="images/golden-axe/opening/f002558.png" width="224" alt="Golden Axe screenshot"></a> <a href="images/golden-axe/opening/f002854.png"><img src="images/golden-axe/opening/f002854.png" width="224" alt="Golden Axe screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 76 pictures: [screenshot gallery](Golden-Axe-Screenshots).

## Hidden features and debug menus

Some of these need a small [IPS patch](Glossary#ips-patch) to the game. Before patching, check that your copy is the same retail ROM the patches were made for: [CRC32](Glossary#crc32-and-sha-256) `bc944a98`, SHA-256 `589f11329d3a77a0a36d889ffa504c03acf822340f946cfffb284fc50cffdef1`. Then follow [How to apply a patch](How-to-apply-a-patch). Button names are explained in the [glossary](Glossary#buttons-x1-x4-y1-y4-a-b-start).

<table>
<tr><td><a href="#hidden-stage-select"><img src="images/golden-axe/debug/screen-0488895994.png" width="224" alt="Hidden stage select"><br><sub>Hidden stage select</sub></a></td><td><a href="#sound-test-option-menu"><img src="images/golden-axe/debug/ga-combined-boot-sound.png" width="224" alt="Sound test (Option menu)"><br><sub>Sound test (Option menu)</sub></a></td></tr>
</table>

### Hidden stage select

**Needs a patch:** [download stage-select-minimal.ips](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/patches/golden-axe/stage-select-minimal.ips) (14 bytes) · Tested in an emulator.

A stage select left unused in the title screen code. It lists STAGE1 to STAGE6 and the bonus maps (ST1 BONUS ...) and starts the game at the chosen stage. The game never switches it on; the patch does.

**How to get there** (with the patch applied):

1. Switch on the console and wait at the title (the run waited about 30 seconds)
2. Press START: the ARCADE / DUEL / BEGINNER / OPTION menu appears (with the combined patch the OPTION / SOUND TEST layer shows over the title first; press B to get to the menu)
3. With the combined patch press X3 three times (OPTION) and A: SELECT STAGE opens; with the stage select patch the stage name shows on the title under PRESS START
4. Press X2 / X4 to step the stage (STAGE1, ST1 BONUS, STAGE2 ...)
5. Press A for SELECT PLAYER, A to pick a fighter, then A to page through the story text

**What you should see:** SELECT STAGE with the stage name; the game then starts at the chosen stage (STAGE2 was checked: the stage 2 HUD and terrain appear).

**How to leave:** No way back to the menu found: B does nothing on SELECT STAGE and START only darkens it (SELECT STAGE / PRESS START). Switch the console off.

<table>
<tr><td valign="top"><a href="images/golden-axe/debug/screen-0488895994.png"><img src="images/golden-axe/debug/screen-0488895994.png" width="224" alt="The title screen with the hidden stage number (STAGE2) shown under PRESS START."></a><br><sub>The title screen with the hidden stage number (STAGE2) shown under PRESS START.</sub></td><td valign="top"><a href="images/golden-axe/debug/screen-4e3c6e6b74.png"><img src="images/golden-axe/debug/screen-4e3c6e6b74.png" width="224" alt="SELECT STAGE: the chosen stage is shown before play."></a><br><sub>SELECT STAGE: the chosen stage is shown before play.</sub></td><td valign="top"><a href="images/golden-axe/debug/screen-734a385878.png"><img src="images/golden-axe/debug/screen-734a385878.png" width="224" alt="The game starts on the chosen stage (stage 2)."></a><br><sub>The game starts on the chosen stage (stage 2).</sub></td></tr>
<tr><td valign="top"><a href="images/golden-axe/debug/ga-select-stage-1.png"><img src="images/golden-axe/debug/ga-select-stage-1.png" width="224" alt="SELECT STAGE (STAGE1), opened from the title menu's OPTION with the combined patch"></a><br><sub>SELECT STAGE (STAGE1), opened from the title menu's OPTION with the combined patch</sub></td><td valign="top"><a href="images/golden-axe/debug/ga-select-stage-st1-bonus.png"><img src="images/golden-axe/debug/ga-select-stage-st1-bonus.png" width="224" alt="X2 steps to ST1 BONUS"></a><br><sub>X2 steps to ST1 BONUS</sub></td><td valign="top"><a href="images/golden-axe/debug/ga-select-stage-2.png"><img src="images/golden-axe/debug/ga-select-stage-2.png" width="224" alt="X2 again: STAGE2"></a><br><sub>X2 again: STAGE2</sub></td></tr>
<tr><td valign="top"><a href="images/golden-axe/title-menus/f002002.png"><img src="images/golden-axe/title-menus/f002002.png" width="224" alt="A goes on to SELECT PLAYER"></a><br><sub>A goes on to SELECT PLAYER</sub></td><td valign="top"><a href="images/golden-axe/debug/ga-stage2-gameplay.png"><img src="images/golden-axe/debug/ga-stage2-gameplay.png" width="224" alt="After the story text the game starts at stage 2"></a><br><sub>After the story text the game starts at stage 2</sub></td></tr>
</table>

### Sound test (Option menu)

**Works on the unmodified game** (no patch needed) · Tested in an emulator.

An ordinary SOUND TEST row on the game's own OPTION screen that plays any sound by number.

**How to get there**:

1. Switch on the console and press START at PRESS START
2. On the ARCADE / DUEL / BEGINNER / OPTION menu press X3 three times (OPTION) and A
3. Press X3 once to move to SOUND TEST
4. Press X2 / X4 to step through the sounds (COIN, SELECT ...)
5. Press A to play it

**What you should see:** The OPTION screen (LIFE METER, SOUND TEST); the SOUND TEST row shows the sound's name and A plays it.

**How to leave:** Press B to return to the title menu

<table>
<tr><td valign="top"><a href="images/golden-axe/debug/ga-combined-boot-sound.png"><img src="images/golden-axe/debug/ga-combined-boot-sound.png" width="224" alt="The Option menu on the unmodified game with SOUND TEST."></a><br><sub>The Option menu on the unmodified game with SOUND TEST.</sub></td><td valign="top"><a href="images/golden-axe/debug/ga-option-menu.png"><img src="images/golden-axe/debug/ga-option-menu.png" width="224" alt="The OPTION screen from the normal title menu (LIFE METER / SOUND TEST)"></a><br><sub>The OPTION screen from the normal title menu (LIFE METER / SOUND TEST)</sub></td><td valign="top"><a href="images/golden-axe/debug/ga-sound-test-coin.png"><img src="images/golden-axe/debug/ga-sound-test-coin.png" width="224" alt="X3 moves to SOUND TEST; the first sound is COIN"></a><br><sub>X3 moves to SOUND TEST; the first sound is COIN</sub></td></tr>
<tr><td valign="top"><a href="images/golden-axe/debug/ga-sound-test-select.png"><img src="images/golden-axe/debug/ga-sound-test-select.png" width="224" alt="X2 steps to the next sound, SELECT; A plays it"></a><br><sub>X2 steps to the next sound, SELECT; A plays it</sub></td></tr>
</table>

## Link play

Two players can play against each other with two consoles and a link cable.
Modes: 2PLAYER MODE / DUEL.
Menu text: 2PLAYER_MODE.
**Tested with two consoles:** linked play works in our own emulator (two emulated consoles connected by an emulated cable, not real hardware).

Screenshots from the two-console test:

<table>
<tr><td valign="top"><a href="images/golden-axe/link-play/consoleA.png"><img src="images/golden-axe/link-play/consoleA.png" width="224" alt="Console A: two-player fight over the link cable"></a><br><sub>Console A: two-player fight over the link cable</sub></td><td valign="top"><a href="images/golden-axe/link-play/consoleB.png"><img src="images/golden-axe/link-play/consoleB.png" width="224" alt="Console B: the same fight"></a><br><sub>Console B: the same fight</sub></td></tr>
</table>


## Controls

The game reads all eleven buttons (X1-X4, Y1-Y4, A, B and START). Its code checks X1, X2, X3, X4, Y4, A, B individually; Y1, Y2, Y3, START are read but no individual check for them was found.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Graphics: SDK display helper (initialises the screen (layers, windows, palettes, sprite table)).
  - Save (EEPROM): SDK save library (standard build) (unlocks the cartridge save EEPROM for writing (write-enable); reads a word from the save EEPROM in the cartridge; writes a word to the save EEPROM in the cartridge).

<details><summary>Library routines found in this ROM (5)</summary>

| Routine | ROM offset |
|---|---|
| sdk_display_init | 0x3c031a |
| ws_eeprom_write_unlock | 0x3c29c5 |
| ws_eeprom_read_word | 0x3c2a22 |
| ws_eeprom_write_word | 0x3c2ac8 |
| _LMUL | 0x3dc675 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 202 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `03e2` (held, 1 byte), `03e3` (held, 1 byte), `03e4` (held, 1 byte), `03e5` (held, 1 byte), `130c` (held, 1 byte), `2000` (held, 2 bytes), `2004` (held, 1 byte), `2005` (held, 1 byte), `2006` (changed, 1 byte), `2007` (changed, 1 byte), `2008` (held|changed, 1 byte), `2009` (held|changed, 1 byte), `26d4` (changed, 1 byte), `26d5` (changed, 1 byte), `26d6` (held, 1 byte), `26d7` (held, 1 byte), `26d8` (held|changed, 1 byte), `26d9` (held|changed, 1 byte), `e6d4` (changed, 1 byte), `e6d5` (changed, 1 byte), `e6d6` (held, 1 byte), `e6d7` (held, 1 byte), `e6d8` (held|changed, 1 byte), `e6d9` (held|changed, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4.
- **ROM:** 4 MB (32 Mbit), Bandai 2001 mapper; SHA-1 `87661841ca63e99b04c0f6dc4ba3454c897e0c6d`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [3](https://gamefaqs.gamespot.com/boards/566157-golden-axe?filter=4) [4](https://strategywiki.org/w/index.php?title=Golden_Axe/Versions&).

<details><summary>Text found in the ROM (1 strings: other 1)</summary>

| ROM offset | Text |
|---|---|
| 0x3b3e36 | CREDIT |

</details>
