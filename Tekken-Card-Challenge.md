# Tekken Card Challenge

**Japanese title:** 鉄拳 カードチャレンジ（てっけん かーどちゃれんじ）

<a href="images/tekken-card-challenge/title-menus/f000364.png"><img src="images/tekken-card-challenge/title-menus/f000364.png" width="224" alt="Tekken Card Challenge screenshot"></a>

**Tekken Card Challenge** (Japanese: 鉄拳 カードチャレンジ) is a WonderSwan game. **Release:** Japan: 17 June 1999. It was probably developed by Namco and published by Bandai. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (8 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `96a9ce5e56dc0c9648027ad4454e6f35e88d9a07`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/tekken-card-challenge/opening/f001152.png"><img src="images/tekken-card-challenge/opening/f001152.png" width="224" alt="Tekken Card Challenge screenshot"></a> <a href="images/tekken-card-challenge/opening/f001270.png"><img src="images/tekken-card-challenge/opening/f001270.png" width="224" alt="Tekken Card Challenge screenshot"></a> <a href="images/tekken-card-challenge/opening/f001810.png"><img src="images/tekken-card-challenge/opening/f001810.png" width="224" alt="Tekken Card Challenge screenshot"></a> <a href="images/tekken-card-challenge/opening/f001976.png"><img src="images/tekken-card-challenge/opening/f001976.png" width="224" alt="Tekken Card Challenge screenshot"></a> <a href="images/tekken-card-challenge/opening/f003206.png"><img src="images/tekken-card-challenge/opening/f003206.png" width="224" alt="Tekken Card Challenge screenshot"></a> <a href="images/tekken-card-challenge/opening/f006046.png"><img src="images/tekken-card-challenge/opening/f006046.png" width="224" alt="Tekken Card Challenge screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 30 pictures: [screenshot gallery](Tekken-Card-Challenge-Screenshots).

## Controls

The game reads X1, X2, X3, X4, Y1, Y2, Y3, Y4.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **Code analysis:** our Ghidra analysis of this ROM currently identifies 190 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `1800` (held, 1 byte), `1802` (just pressed, 1 byte), `1804` (auto-repeat, 1 byte), `1808` (previous frame, 1 byte), `1816` (just pressed, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4.
- **ROM:** 1 MB (8 Mbit), Bandai 2001 mapper; SHA-1 `96a9ce5e56dc0c9648027ad4454e6f35e88d9a07`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games).
