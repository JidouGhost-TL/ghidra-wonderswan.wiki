# Mr. Driller

**Japanese title:** ミスタードリラー（みすたーどりらー）

<a href="images/mr-driller/title-menus/f000554.png"><img src="images/mr-driller/title-menus/f000554.png" width="224" alt="Mr. Driller screenshot"></a>

**Mr. Driller** (Japanese: ミスタードリラー) is a WonderSwan Color game. **Release:** Japan: 15 April 2001. It was developed and published by Namco. The cartridge header declares battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `209232f1e91c05140529d466c0ef6b7ad3386de1`).

**What's documented here:** what the code reveals about Save reset button combo (could not be triggered in the emulator); partial notes on its save data; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Hidden features and debug menus](#hidden-features-and-debug-menus) · [Save data](#save-data) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/mr-driller/opening/f000050.png"><img src="images/mr-driller/opening/f000050.png" width="224" alt="Mr. Driller screenshot"></a> <a href="images/mr-driller/opening/f000230.png"><img src="images/mr-driller/opening/f000230.png" width="224" alt="Mr. Driller screenshot"></a> <a href="images/mr-driller/opening/f000774.png"><img src="images/mr-driller/opening/f000774.png" width="224" alt="Mr. Driller screenshot"></a> <a href="images/mr-driller/opening/f001618.png"><img src="images/mr-driller/opening/f001618.png" width="224" alt="Mr. Driller screenshot"></a> <a href="images/mr-driller/opening/f001978.png"><img src="images/mr-driller/opening/f001978.png" width="224" alt="Mr. Driller screenshot"></a> <a href="images/mr-driller/opening/f005488.png"><img src="images/mr-driller/opening/f005488.png" width="224" alt="Mr. Driller screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 46 pictures: [screenshot gallery](Mr-Driller-Screenshots).

## Hidden features and debug menus

These are in the unmodified game, but we could not trigger them in the emulator; the steps are what the game code expects. Button names (X1-X4, Y1-Y4) are explained in the [glossary](Glossary#buttons-x1-x4-y1-y4-a-b-start).

### Save reset button combo

**Hidden in the unmodified game** (no patch needed) · Found in the code; we could not trigger it in Mesen 2.

A hidden start-up button combination. When it is held, the game skips its usual check of the saved data and instead copies the factory default values over the save (and its backup copy), which in effect clears the save. Found in the code; we could not show its effect in the emulator: the combination does take the game's reset path, but nothing changes on screen and we did not compare a real save before and after.

**How to get there**:

1. Hold Y1+Y2+Y3+Y4+A+B while switching on

**What you should see:** Nothing visible: the namco logo and the story intro look the same as on a normal start. By the game code, the save is reset to its defaults.

**How to leave:** Nothing to leave; the game continues starting up normally.

## Save data

**Detailed save map:** [Mr. Driller save map](Mr-Driller-Save-map): every field, where it sits and what it means.

The game's save code uses battery-backed SRAM on the cartridge.

No checksum over the save blocks was found.

**What the save holds:** 10 fields are mapped, including st0000_gap, st0000_, st1000_gap, st1048_gap, stc998_c, stcb47_cb, stcd45_cd, stcd45_gapcd.

## Controls

The game reads all eleven buttons (X1-X4, Y1-Y4, A, B and START). Its code checks X1, X2, X3, X4, A, B, START individually; Y1, Y2, Y3, Y4 are read but no individual check for them was found.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Sound: sound data (a set of twelve built-in instrument waveforms).
- **Code analysis:** work in progress; 207 functions identified so far. How much of the game's code that covers is not known yet.
- **Button state in RAM:** `010a` (held, 1 byte), `010b` (just pressed, 1 byte), `010c` (auto-repeat, 1 byte), `010d` (just released, 1 byte), `010f` (previous frame, 1 byte), `0157` (held, 1 byte), `0158` (just pressed, 1 byte), `0159` (previous frame, 1 byte); bit values (hex): 1=A, 2=B, 8=START, 10=X2, 20=X4, 40=X1, 80=X3.
- **ROM:** 2 MiB (16 Mbit), Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `209232f1e91c05140529d466c0ef6b7ad3386de1`.
- **Sources** for the release date and developer: [1](https://en.wikipedia.org/wiki/Mr._Driller_(video_game)) [2](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [3](https://gamefaqs.gamespot.com/ps5/369830-mr-driller/images) [4](https://www.wsx.wiki/game/mr-driller) [5](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games).
