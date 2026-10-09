# Space Invaders

**Japanese title:** スペースインベーダー（すぺーすいんべーだー）

<a href="images/space-invaders/title-menus/f000730.png"><img src="images/space-invaders/title-menus/f000730.png" width="224" alt="Space Invaders screenshot"></a>

**Space Invaders** (Japanese: スペースインベーダー) is a WonderSwan game. **Release:** Japan: 13 May 1999. It was developed by Taito and published by Sunsoft. The cartridge has no save memory. This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `54dd6e3fe81a8a384a0ffdd7a39211a5de9174c7`).

**What's documented here:** developer display codes, debug mode pause menu that work on the unmodified game; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Hidden features and debug menus](#hidden-features-and-debug-menus) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/space-invaders/opening/f000684.png"><img src="images/space-invaders/opening/f000684.png" width="224" alt="Space Invaders screenshot"></a> <a href="images/space-invaders/opening/f001224.png"><img src="images/space-invaders/opening/f001224.png" width="224" alt="Space Invaders screenshot"></a> <a href="images/space-invaders/opening/f002254.png"><img src="images/space-invaders/opening/f002254.png" width="224" alt="Space Invaders screenshot"></a> <a href="images/space-invaders/opening/f002626.png"><img src="images/space-invaders/opening/f002626.png" width="224" alt="Space Invaders screenshot"></a> <a href="images/space-invaders/opening/f004022.png"><img src="images/space-invaders/opening/f004022.png" width="224" alt="Space Invaders screenshot"></a> <a href="images/space-invaders/opening/f004100.png"><img src="images/space-invaders/opening/f004100.png" width="224" alt="Space Invaders screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 43 pictures: [screenshot gallery](Space-Invaders-Screenshots).

## Hidden features and debug menus

These work on the unmodified game. Button names (X1-X4, Y1-Y4) are explained in the [glossary](Glossary#buttons-x1-x4-y1-y4-a-b-start).

<table>
<tr><td><a href="#developer-display-codes"><img src="images/space-invaders/debug/si-code2-shot.png" width="224" alt="Developer display codes"><br><sub>Developer display codes</sub></a></td><td><a href="#debug-mode-pause-menu"><img src="images/space-invaders/debug/attract-score-table-enter-code-here.png" width="224" alt="Debug mode pause menu"><br><sub>Debug mode pause menu</sub></a></td></tr>
</table>

### Developer display codes

**Hidden in the unmodified game** (no patch needed) · Tested in an emulator.

Three more button codes, entered on the same original-mode attract screen as the debug menu code. Code 2 adds a SHOT counter under ROUND in the side panel. Code 4 adds a 4-digit meter in the bottom right corner that shows the screen line the display is drawing (a timing aid for developers). Code 3 is accepted by the game, but in our test nothing changed on screen at the start of play.

**How to get there**:

1. Switch on the console; at the title press START, then START again for ゲームセレクト (game select)
2. Press A for オリジナルモード (original mode)
3. Wait, pressing nothing, until the PLAY SPACE INVADERS screen with the SCORE ADVANCE TABLE appears
4. Enter one code: code 2 = X1 X2 X3 X4 Y1 Y3 Y4 Y2; code 3 = Y1 Y2 Y3 Y4 X1 X4 X3 X2; code 4 = Y1 Y2 Y3 Y4 X1 X1 X3 X3
5. Press START, then A (1 PLAYER) to play

**What you should see:** Code 2: "SHOT" with a counter under ROUND. Code 4: a 4-digit number at the bottom right. Code 3: no visible change.

**How to leave:** Entering the same code again switches it off; switching the console off also clears it.

<table>
<tr><td valign="top"><a href="images/space-invaders/debug/attract-score-table-enter-code-here.png"><img src="images/space-invaders/debug/attract-score-table-enter-code-here.png" width="224" alt="The ORIGINAL MODE attract screen (SCORE ADVANCE TABLE) where the codes are entered."></a><br><sub>The ORIGINAL MODE attract screen (SCORE ADVANCE TABLE) where the codes are entered.</sub></td><td valign="top"><a href="images/space-invaders/debug/codes-2-4-shot-counter-and-line-meter.png"><img src="images/space-invaders/debug/codes-2-4-shot-counter-and-line-meter.png" width="224" alt="Codes 2 and 4 in play: a SHOT counter under ROUND and a 4-digit number at the bottom right."></a><br><sub>Codes 2 and 4 in play: a SHOT counter under ROUND and a 4-digit number at the bottom right.</sub></td><td valign="top"><a href="images/space-invaders/debug/si-code2-shot.png"><img src="images/space-invaders/debug/si-code2-shot.png" width="224" alt="Code 2: a SHOT counter appears under ROUND."></a><br><sub>Code 2: a SHOT counter appears under ROUND.</sub></td></tr>
<tr><td valign="top"><a href="images/space-invaders/debug/si-code4-meter.png"><img src="images/space-invaders/debug/si-code4-meter.png" width="224" alt="Code 4: a 4-digit line meter appears at the bottom right."></a><br><sub>Code 4: a 4-digit line meter appears at the bottom right.</sub></td><td valign="top"><a href="images/space-invaders/debug/si-code3-none.png"><img src="images/space-invaders/debug/si-code3-none.png" width="224" alt="Code 3: accepted, but nothing changes on screen."></a><br><sub>Code 3: accepted, but nothing changes on screen.</sub></td></tr>
</table>

### Debug mode pause menu

**Hidden in the unmodified game** (no patch needed) · Tested in an emulator.

A "DEBUG MODE" page that replaces the normal pause screen once a button code is entered. NO DEATH makes you invincible (ON/OFF); the other lines set the timing and speed of your cannon (PLAYER TIME, PLAYER SPEED), your shots (BEAM TIME, BEAM SPEED), the invaders (INVADER TIME), their missiles (MISSILE TIME, MISSILE SPEED) and the UFO (UFO TIME, UFO SPEED). The code only works on the attract screen of the original mode, not on the score table shown right after power-on.

**How to get there**:

1. Switch on the console; at the title press START, then START again for ゲームセレクト (game select)
2. Press A for オリジナルモード (original mode)
3. Wait, pressing nothing, until the PLAY SPACE INVADERS screen with the SCORE ADVANCE TABLE appears
4. While the table is shown press X1 X2 X3 X4 Y1 Y2 Y3 Y4
5. Press START, then A (1 PLAYER) to play
6. Press START during play to pause
7. Move the cursor with X3 / X1; X2 raises the value (NO DEATH switches between OFF and ON)

**What you should see:** The pause screen shows "DEBUG MODE" with NO DEATH (OFF) and the time and speed values over the playfield.

**How to leave:** Press START: play resumes with the new settings. START again pauses back into the page.

<table>
<tr><td valign="top"><a href="images/space-invaders/debug/attract-score-table-enter-code-here.png"><img src="images/space-invaders/debug/attract-score-table-enter-code-here.png" width="224" alt="The ORIGINAL MODE attract screen (SCORE ADVANCE TABLE) where the codes are entered."></a><br><sub>The ORIGINAL MODE attract screen (SCORE ADVANCE TABLE) where the codes are entered.</sub></td><td valign="top"><a href="images/space-invaders/debug/pause-debug-mode-menu.png"><img src="images/space-invaders/debug/pause-debug-mode-menu.png" width="224" alt="The DEBUG MODE pause menu: NO DEATH, player, beam, invader, missile and UFO speeds and times."></a><br><sub>The DEBUG MODE pause menu: NO DEATH, player, beam, invader, missile and UFO speeds and times.</sub></td><td valign="top"><a href="images/space-invaders/debug/si-debug-edited.png"><img src="images/space-invaders/debug/si-debug-edited.png" width="224" alt="The DEBUG MODE pause page after editing: PLAYER SPEED raised to 02 and NO DEATH switched ON."></a><br><sub>The DEBUG MODE pause page after editing: PLAYER SPEED raised to 02 and NO DEATH switched ON.</sub></td></tr>
</table>

## Link play

Two players can play against each other with two consoles and a link cable.
Modes: 2P対戦モード.
Menu text: オリジナルモード/2P対戦モード/オプション設定.
Seen on screen in our own play of the game.

**Tested with two consoles:** both sides of the link running in our own emulator (two emulated consoles connected by an emulated cable, not real hardware):

<table>
<tr><td valign="top"><a href="images/space-invaders/link-play/consoleA.png"><img src="images/space-invaders/link-play/consoleA.png" width="224" alt="Console A: two-player link match"></a><br><sub>Console A: two-player link match</sub></td><td valign="top"><a href="images/space-invaders/link-play/consoleA.png"><img src="images/space-invaders/link-play/consoleA.png" width="224" alt="Console B: the same match"></a><br><sub>Console B: the same match</sub></td></tr>
</table>


## Controls

The game reads all eleven buttons (X1-X4, Y1-Y4, A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **Code analysis:** our Ghidra analysis of this ROM currently identifies 132 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `0102` (held, 2 bytes); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 1 MB (8 Mbit), Bandai 2001 mapper; SHA-1 `54dd6e3fe81a8a384a0ffdd7a39211a5de9174c7`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games).

<details><summary>Text found in the ROM (4 strings: copyright notices 2, debug messages 1, title and build text 1)</summary>

| ROM offset | Text |
|---|---|
| 0xe0098 | DEBUG MODE |
| 0xe0bca | @ SUNSOFT 1999 |
| 0xe0be7 | @ TAITO CORP. 1978,1999 |
| 0xe0c06 | LICENSED BY BANDAI |

</details>
