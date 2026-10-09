# Hanjuku Hero: Aa, Sekai yo Hanjuku Nare...!!

**Japanese title:** 半熟英雄 ああ、世界よ半熟なれ…!!（はんじゅくひーろー ああ せかいよはんじゅくなれ）

<a href="images/hanjuku-hero-aa-sekai-yo-hanjuku-nare/title-menus/f000570.png"><img src="images/hanjuku-hero-aa-sekai-yo-hanjuku-nare/title-menus/f000570.png" width="224" alt="Hanjuku Hero: Aa, Sekai yo Hanjuku Nare...!! screenshot"></a>

**Hanjuku Hero: Aa, Sekai yo Hanjuku Nare...!!** (Japanese: 半熟英雄 ああ、世界よ半熟なれ…!!) is a WonderSwan Color game. **Release:** Japan: 14 February 2002. It was developed by Sting and published by Squaresoft. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan, revision 1 ([retail ROM](Glossary#retail-rom) SHA-1 `2e3f221d6965f53b29586d2019ee81dec6d1ac30`).

**What's documented here:** a map of the save data; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Save data](#save-data) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/hanjuku-hero-aa-sekai-yo-hanjuku-nare/opening/f000548.png"><img src="images/hanjuku-hero-aa-sekai-yo-hanjuku-nare/opening/f000548.png" width="224" alt="Hanjuku Hero: Aa, Sekai yo Hanjuku Nare...!! screenshot"></a> <a href="images/hanjuku-hero-aa-sekai-yo-hanjuku-nare/opening/f000710.png"><img src="images/hanjuku-hero-aa-sekai-yo-hanjuku-nare/opening/f000710.png" width="224" alt="Hanjuku Hero: Aa, Sekai yo Hanjuku Nare...!! screenshot"></a> <a href="images/hanjuku-hero-aa-sekai-yo-hanjuku-nare/opening/f002230.png"><img src="images/hanjuku-hero-aa-sekai-yo-hanjuku-nare/opening/f002230.png" width="224" alt="Hanjuku Hero: Aa, Sekai yo Hanjuku Nare...!! screenshot"></a> <a href="images/hanjuku-hero-aa-sekai-yo-hanjuku-nare/opening/f002966.png"><img src="images/hanjuku-hero-aa-sekai-yo-hanjuku-nare/opening/f002966.png" width="224" alt="Hanjuku Hero: Aa, Sekai yo Hanjuku Nare...!! screenshot"></a> <a href="images/hanjuku-hero-aa-sekai-yo-hanjuku-nare/opening/f004434.png"><img src="images/hanjuku-hero-aa-sekai-yo-hanjuku-nare/opening/f004434.png" width="224" alt="Hanjuku Hero: Aa, Sekai yo Hanjuku Nare...!! screenshot"></a> <a href="images/hanjuku-hero-aa-sekai-yo-hanjuku-nare/opening/f004614.png"><img src="images/hanjuku-hero-aa-sekai-yo-hanjuku-nare/opening/f004614.png" width="224" alt="Hanjuku Hero: Aa, Sekai yo Hanjuku Nare...!! screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 25 pictures: [screenshot gallery](Hanjuku-Hero-Aa-Sekai-yo-Hanjuku-Nare-Screenshots).

## Save data


No checksum over the save blocks was found.

**What the save holds:** 11 fields are mapped; their meanings are not named yet.

**Detailed map of the saved fields traced so far: [Hanjuku Hero: Aa, Sekai yo Hanjuku Nare...!! save map](Hanjuku-Hero-Aa-Sekai-yo-Hanjuku-Nare-Save-map)**

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - System: SDK boot code (shows the 'colour-only' warning screen when a WonderSwan Color game is started on a monochrome WonderSwan); graphics for the colour-only warning screen (tile set used by the monochrome fallback); graphics for the colour-only warning screen (the part shared by the older tile sets).
- **Code analysis:** our Ghidra analysis of this ROM currently identifies 158 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `0134` (held, 2 bytes), `0136` (just pressed, 2 bytes), `0138` (held, 2 bytes), `013a` (just pressed, 2 bytes), `013c` (auto-repeat, 2 bytes), `013e` (held, 2 bytes), `0cdc` (held, 1 byte), `0cdd` (held, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 4 MB (32 Mbit), Bandai 2001 mapper; SHA-1 `2e3f221d6965f53b29586d2019ee81dec6d1ac30`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/%E3%83%AF%E3%83%B3%E3%83%80%E3%83%BC%E3%82%B9%E3%83%AF%E3%83%B3%E3%81%AE%E3%82%B2%E3%83%BC%E3%83%A0%E3%82%BF%E3%82%A4%E3%83%88%E3%83%AB%E4%B8%80%E8%A6%A7) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games).

<details><summary>Text found in the ROM (3 strings: staff credits 2, version 1)</summary>

| ROM offset | Text |
|---|---|
| 0x37f3b0 | 01-11-27 V1.50 BANDAI / STING |
| 0x3fa223 | 　たんとうした　スティングの　メンバ－！ |
| 0x3fac68 | 　オ－ル　メンバ－　オブ　スクウェア！ |

</details>
