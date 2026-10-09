# Terrors

**Japanese title:** TERRORS（てらーず）

<a href="images/terrors/title-menus/f000362.png"><img src="images/terrors/title-menus/f000362.png" width="224" alt="Terrors screenshot"></a>

**Terrors** (Japanese: TERRORS) is a WonderSwan game. **Release:** Japan: 5 August 1999. It was probably developed by Megas and published by Bandai. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `7148d750f12b5da9a0efd99f5a5a7ccadecbdf60`).

**What's documented here:** a map of the save data; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Save data](#save-data) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/terrors/opening/f000002.png"><img src="images/terrors/opening/f000002.png" width="224" alt="Terrors screenshot"></a> <a href="images/terrors/opening/f000722.png"><img src="images/terrors/opening/f000722.png" width="224" alt="Terrors screenshot"></a> <a href="images/terrors/title-menus/f000002.png"><img src="images/terrors/title-menus/f000002.png" width="224" alt="Terrors screenshot"></a> <a href="images/terrors/title-menus/f000362.png"><img src="images/terrors/title-menus/f000362.png" width="224" alt="Terrors screenshot"></a> <a href="images/terrors/title-menus/f000454.png"><img src="images/terrors/title-menus/f000454.png" width="224" alt="Terrors screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 5 pictures: [screenshot gallery](Terrors-Screenshots).

## Save data


No checksum over the save blocks was found.

**What the save holds:** 9 fields are mapped; their meanings are not named yet.

**Detailed map of the saved fields traced so far: [Terrors save map](Terrors-Save-map)**

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START). Its code checks X3, X4, Y1, Y2, Y3, Y4, B, START individually; X1, X2, A are read but no individual check for them was found.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Other: shared game-engine routine (smoothly moves the screen scroll between two positions over time).
- **Code analysis:** our Ghidra analysis of this ROM currently identifies 142 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `04c4` (just pressed, 2 bytes), `04c6` (held, 2 bytes); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 4 MB (32 Mbit), Bandai 2001 mapper; SHA-1 `7148d750f12b5da9a0efd99f5a5a7ccadecbdf60`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games).
