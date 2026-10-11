# Chocobo no Fushigi na Dungeon for WonderSwan

**Japanese title:** チョコボの不思議なダンジョン for ワンダースワン（ちょこぼのふしぎなだんじょん ふぉー わんだーすわん）

<a href="images/chocobo-no-fushigi-na-dungeon-for-wonderswan/title-menus/f000906.png"><img src="images/chocobo-no-fushigi-na-dungeon-for-wonderswan/title-menus/f000906.png" width="224" alt="Chocobo no Fushigi na Dungeon for WonderSwan screenshot"></a>

**Chocobo no Fushigi na Dungeon for WonderSwan** (Japanese: チョコボの不思議なダンジョン for ワンダースワン) is a WonderSwan game. **Release:** Japan: 4 March 1999. It was developed by TOSE and published by Bandai. The cartridge header declares battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan, revision 3 ([retail ROM](Glossary#retail-rom) SHA-1 `f7a65e95a8e97f35ec2419897ad96af1e1d49676`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/chocobo-no-fushigi-na-dungeon-for-wonderswan/opening/f022572.png"><img src="images/chocobo-no-fushigi-na-dungeon-for-wonderswan/opening/f022572.png" width="224" alt="Chocobo no Fushigi na Dungeon for WonderSwan screenshot"></a> <a href="images/chocobo-no-fushigi-na-dungeon-for-wonderswan/title-menus/f000092.png"><img src="images/chocobo-no-fushigi-na-dungeon-for-wonderswan/title-menus/f000092.png" width="224" alt="Chocobo no Fushigi na Dungeon for WonderSwan screenshot"></a> <a href="images/chocobo-no-fushigi-na-dungeon-for-wonderswan/title-menus/f000326.png"><img src="images/chocobo-no-fushigi-na-dungeon-for-wonderswan/title-menus/f000326.png" width="224" alt="Chocobo no Fushigi na Dungeon for WonderSwan screenshot"></a> <a href="images/chocobo-no-fushigi-na-dungeon-for-wonderswan/title-menus/f000578.png"><img src="images/chocobo-no-fushigi-na-dungeon-for-wonderswan/title-menus/f000578.png" width="224" alt="Chocobo no Fushigi na Dungeon for WonderSwan screenshot"></a> <a href="images/chocobo-no-fushigi-na-dungeon-for-wonderswan/title-menus/f000906.png"><img src="images/chocobo-no-fushigi-na-dungeon-for-wonderswan/title-menus/f000906.png" width="224" alt="Chocobo no Fushigi na Dungeon for WonderSwan screenshot"></a> <a href="images/chocobo-no-fushigi-na-dungeon-for-wonderswan/title-menus/f004328.png"><img src="images/chocobo-no-fushigi-na-dungeon-for-wonderswan/title-menus/f004328.png" width="224" alt="Chocobo no Fushigi na Dungeon for WonderSwan screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 37 pictures: [screenshot gallery](Chocobo-no-Fushigi-na-Dungeon-for-WonderSwan-Screenshots).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; initialises/resets the sound system (clears all tracks, sets hardware defaults)); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (3)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x1f086f |
| sdk_sound_update_channel_mask | 0x1f0843 |
| sdk_sound_init | 0x1f0022 |

</details>

- **Code analysis:** work in progress; 861 functions identified so far. How much of the game's code that covers is not known yet.
- **ROM:** 2 MiB (16 Mbit), Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `f7a65e95a8e97f35ec2419897ad96af1e1d49676`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/%E3%83%AF%E3%83%B3%E3%83%80%E3%83%BC%E3%82%B9%E3%83%AF%E3%83%B3%E3%81%AE%E3%82%B2%E3%83%BC%E3%83%A0%E3%82%BF%E3%82%A4%E3%83%88%E3%83%AB%E4%B8%80%E8%A6%A7) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games).
