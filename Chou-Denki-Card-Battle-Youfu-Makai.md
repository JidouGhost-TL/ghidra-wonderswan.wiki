# Chou Denki Card Battle: Youfu Makai

**Japanese title:** KAPPA GAMES 超伝奇カードバトル「妖符魔界」菊地秀行（かっぱ げーむず ちょうでんきかーどばとる ようふまかい きくちひでゆき） *(from one source; not confirmed by a second)*

<a href="images/chou-denki-card-battle-youfu-makai/title-menus/f000634.png"><img src="images/chou-denki-card-battle-youfu-makai/title-menus/f000634.png" width="224" alt="Chou Denki Card Battle: Youfu Makai screenshot"></a>

**Chou Denki Card Battle: Youfu Makai** (Japanese: KAPPA GAMES 超伝奇カードバトル「妖符魔界」菊地秀行) is a WonderSwan game. **Release:** Japan: 16 December 1999. It was probably developed and published by Kobunsha. The cartridge header declares battery-backed [SRAM](Glossary#sram) on the cartridge (8 KB). This page documents one cartridge version. **Version:** Japan, revision 3 ([retail ROM](Glossary#retail-rom) SHA-1 `c4436a59fd830ba6af2d63462f71e1ab1cfa3212`).

**What's documented here:** partial notes on its save data; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Save data](#save-data) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/chou-denki-card-battle-youfu-makai/opening/f000002.png"><img src="images/chou-denki-card-battle-youfu-makai/opening/f000002.png" width="224" alt="Chou Denki Card Battle: Youfu Makai screenshot"></a> <a href="images/chou-denki-card-battle-youfu-makai/opening/f000028.png"><img src="images/chou-denki-card-battle-youfu-makai/opening/f000028.png" width="224" alt="Chou Denki Card Battle: Youfu Makai screenshot"></a> <a href="images/chou-denki-card-battle-youfu-makai/opening/f000230.png"><img src="images/chou-denki-card-battle-youfu-makai/opening/f000230.png" width="224" alt="Chou Denki Card Battle: Youfu Makai screenshot"></a> <a href="images/chou-denki-card-battle-youfu-makai/title-menus/f000634.png"><img src="images/chou-denki-card-battle-youfu-makai/title-menus/f000634.png" width="224" alt="Chou Denki Card Battle: Youfu Makai screenshot"></a> <a href="images/chou-denki-card-battle-youfu-makai/title-menus/f000534.png"><img src="images/chou-denki-card-battle-youfu-makai/title-menus/f000534.png" width="224" alt="Chou Denki Card Battle: Youfu Makai screenshot"></a> <a href="images/chou-denki-card-battle-youfu-makai/title-menus/f000866.png"><img src="images/chou-denki-card-battle-youfu-makai/title-menus/f000866.png" width="224" alt="Chou Denki Card Battle: Youfu Makai screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 37 pictures: [screenshot gallery](Chou-Denki-Card-Battle-Youfu-Makai-Screenshots).

## Save data

**Detailed save map:** [Chou Denki Card Battle: Youfu Makai save map](Chou-Denki-Card-Battle-Youfu-Makai-Save-map): every field, where it sits and what it means.

The game's save code uses battery-backed SRAM on the cartridge.

No checksum over the save blocks was found.

**What the save holds:** 16 fields are mapped, including st0100_, st0100_gap, st0100_011d, st0100_011f, st1000_gap, st1006_gap, st100c_gap100c.

## Link play

Two players can play against each other with two consoles and a link cable.
Modes: Communication.
Menu text: Scenario/CPU Battle/Communication/Deck.
**Tested with two consoles:** linked play works in the ghidra-wonderswan emulator (two emulated consoles connected by an emulated cable). These tests used prepared input; this is not a live two-player emulator setup.

Screenshots from the two-console test:

<table>
<tr><td valign="top"><a href="images/chou-denki-card-battle-youfu-makai/link-play/consoleA.png"><img src="images/chou-denki-card-battle-youfu-makai/link-play/consoleA.png" width="224" alt="Both consoles show the same screen: player 1 plays a card"></a><br><sub>Both consoles show the same screen: player 1 plays a card</sub></td><td valign="top"><a href="images/chou-denki-card-battle-youfu-makai/link-play/consoleB.png"><img src="images/chou-denki-card-battle-youfu-makai/link-play/consoleB.png" width="224" alt="Console B: waits while player 1 plays"></a><br><sub>Console B: waits while player 1 plays</sub></td><td valign="top"><a href="images/chou-denki-card-battle-youfu-makai/link-play/consoleA-2.png"><img src="images/chou-denki-card-battle-youfu-makai/link-play/consoleA-2.png" width="224" alt="Console A: waits while player 2 plays"></a><br><sub>Console A: waits while player 2 plays</sub></td></tr>
</table>


## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START). Its code checks X1, X2, Y4, A, B individually; X3, X4, Y1, Y2, Y3, START are read but no individual check for them was found.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. The emulators took different code paths in this sample. Our emulator stopped early; results after that point are not available. Possible cause of the difference: interrupt timing. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; initialises/resets the sound system (clears all tracks, sets hardware defaults)); sound driver data (volume lookup table plus eight vibrato patterns).
- **Code analysis:** analysis incomplete; only 4 functions identified so far. How much of the game's code that covers is not known yet.
- **Button state in RAM:** `011a` (held, 2 bytes), `011c` (just pressed, 2 bytes), `011e` (auto-repeat, 2 bytes); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **Execution recorded outside ROM:** internal RAM 0x00b70-0x00b76, 0x07376-0x0ffff (outside this model's internal RAM; may reflect mirrored addresses or an early emulator stop), SRAM window 0x10000-0x10b6f (cartridge memory, not internal RAM code).
- **ROM:** 2 MiB (16 Mbit), Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `c4436a59fd830ba6af2d63462f71e1ab1cfa3212`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games).
