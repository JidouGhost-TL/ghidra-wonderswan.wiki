# Sangokushi for WonderSwan

**Japanese title:** 三國志 for ワンダースワン（さんごくし ふぉー わんだーすわん）

<a href="images/sangokushi-for-wonderswan/title-menus/f000178.png"><img src="images/sangokushi-for-wonderswan/title-menus/f000178.png" width="224" alt="Sangokushi for WonderSwan screenshot"></a>

**Sangokushi for WonderSwan** (Japanese: 三國志 for ワンダースワン) is a WonderSwan game. **Release:** Japan: 1 April 1999. It was developed and published by Koei. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `d064b94f31b15564c9a3dbd3a68690244ea043ac`).

**What's documented here:** a map of the save data; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Save data](#save-data) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/sangokushi-for-wonderswan/opening/f000072.png"><img src="images/sangokushi-for-wonderswan/opening/f000072.png" width="224" alt="Sangokushi for WonderSwan screenshot"></a> <a href="images/sangokushi-for-wonderswan/opening/f000734.png"><img src="images/sangokushi-for-wonderswan/opening/f000734.png" width="224" alt="Sangokushi for WonderSwan screenshot"></a> <a href="images/sangokushi-for-wonderswan/opening/f000914.png"><img src="images/sangokushi-for-wonderswan/opening/f000914.png" width="224" alt="Sangokushi for WonderSwan screenshot"></a> <a href="images/sangokushi-for-wonderswan/opening/f001460.png"><img src="images/sangokushi-for-wonderswan/opening/f001460.png" width="224" alt="Sangokushi for WonderSwan screenshot"></a> <a href="images/sangokushi-for-wonderswan/opening/f001640.png"><img src="images/sangokushi-for-wonderswan/opening/f001640.png" width="224" alt="Sangokushi for WonderSwan screenshot"></a> <a href="images/sangokushi-for-wonderswan/opening/f002058.png"><img src="images/sangokushi-for-wonderswan/opening/f002058.png" width="224" alt="Sangokushi for WonderSwan screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 12 pictures: [screenshot gallery](Sangokushi-for-WonderSwan-Screenshots).

## Save data


No checksum over the save blocks was found.

**What the save holds:** 71 fields are mapped; their meanings are not named yet.

**Detailed map of the saved fields traced so far: [Sangokushi for WonderSwan save map](Sangokushi-for-WonderSwan-Save-map)**

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. Possible cause of the difference: a hardware detail our emulator does not model yet. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **Code analysis:** our Ghidra analysis of this ROM currently identifies 1,375 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **ROM:** 512 KB (4 Mbit), Bandai 2001 mapper; SHA-1 `d064b94f31b15564c9a3dbd3a68690244ea043ac`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games) [3](https://de.wikipedia.org/wiki/Liste_der_WonderSwan-Spiele).
