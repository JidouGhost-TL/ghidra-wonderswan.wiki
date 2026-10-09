# Rockman EXE N1 Battle

**Japanese title:** ロックマンエグゼ N1バトル（ろっくまんえぐぜ えぬわん ばとる）

<a href="images/rockman-exe-n1-battle/title-menus/f000974.png"><img src="images/rockman-exe-n1-battle/title-menus/f000974.png" width="224" alt="Rockman EXE N1 Battle screenshot"></a>

**Rockman EXE N1 Battle** (Japanese: ロックマンエグゼ N1バトル) is a WonderSwan Color game. **Release:** Japan: 8 August 2003. It was developed by Inti Creates and published by Capcom. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan, revision 1 ([retail ROM](Glossary#retail-rom) SHA-1 `9b4786adca7b83fe66a9d4b9fd4ffaf32abe7656`).

**What's documented here:** a map of the save data; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Save data](#save-data) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/rockman-exe-n1-battle/opening/f000074.png"><img src="images/rockman-exe-n1-battle/opening/f000074.png" width="224" alt="Rockman EXE N1 Battle screenshot"></a> <a href="images/rockman-exe-n1-battle/opening/f000252.png"><img src="images/rockman-exe-n1-battle/opening/f000252.png" width="224" alt="Rockman EXE N1 Battle screenshot"></a> <a href="images/rockman-exe-n1-battle/opening/f001332.png"><img src="images/rockman-exe-n1-battle/opening/f001332.png" width="224" alt="Rockman EXE N1 Battle screenshot"></a> <a href="images/rockman-exe-n1-battle/title-menus/f000434.png"><img src="images/rockman-exe-n1-battle/title-menus/f000434.png" width="224" alt="Rockman EXE N1 Battle screenshot"></a> <a href="images/rockman-exe-n1-battle/title-menus/f000794.png"><img src="images/rockman-exe-n1-battle/title-menus/f000794.png" width="224" alt="Rockman EXE N1 Battle screenshot"></a> <a href="images/rockman-exe-n1-battle/title-menus/f000974.png"><img src="images/rockman-exe-n1-battle/title-menus/f000974.png" width="224" alt="Rockman EXE N1 Battle screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 14 pictures: [screenshot gallery](Rockman-EXE-N1-Battle-Screenshots).

## Save data


No checksum over the save blocks was found.

Save code ([segment:offset](Glossary#addresses-c0002837-0x0500-0x32078a)): writes `205c:005b`; reads not found.

**What the save holds:** 1 fields are mapped; their meanings are not named yet.

**Detailed map of the saved fields traced so far: [Rockman EXE N1 Battle save map](Rockman-EXE-N1-Battle-Save-map)**

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - System: SDK boot code (shows the 'colour-only' warning screen when a WonderSwan Color game is started on a monochrome WonderSwan); graphics for the colour-only warning screen (tile set used by the monochrome fallback); graphics for the colour-only warning screen (the part shared by the older tile sets).

<details><summary>Library routines found in this ROM (1)</summary>

| Routine | ROM offset |
|---|---|
| sdk_display_mono_fallback | 0x3ff8a9 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 14 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **ROM:** 4 MB (32 Mbit), Bandai 2001 mapper; SHA-1 `9b4786adca7b83fe66a9d4b9fd4ffaf32abe7656`.
- **Sources** for the release date and developer: [1](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [2](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [3](https://en.wikipedia.org/wiki/List_of_Capcom_games:_N%E2%80%93R) [4](https://ephemeralenigmascom.wordpress.com/2024/03/12/mega-man-battle-chip-challenge/).
