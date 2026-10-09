# Digimon Adventure: Cathode Tamer

**Japanese title:** デジモンアドベンチャー カソードテイマー（でじもんあどべんちゃー かそーどていまー）

<a href="images/digimon-adventure-cathode-tamer/title-menus/f000544.png"><img src="images/digimon-adventure-cathode-tamer/title-menus/f000544.png" width="224" alt="Digimon Adventure: Cathode Tamer screenshot"></a>

**Digimon Adventure: Cathode Tamer** (Japanese: デジモンアドベンチャー カソードテイマー) is a WonderSwan game. **Release:** Japan: 20 January 2000. It was probably developed by SIMS and published by Bandai. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `0b54cc1d350ab92c42ce8214784389b994562bf6`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/digimon-adventure-cathode-tamer/opening/f000114.png"><img src="images/digimon-adventure-cathode-tamer/opening/f000114.png" width="224" alt="Digimon Adventure: Cathode Tamer screenshot"></a> <a href="images/digimon-adventure-cathode-tamer/title-menus/f000544.png"><img src="images/digimon-adventure-cathode-tamer/title-menus/f000544.png" width="224" alt="Digimon Adventure: Cathode Tamer screenshot"></a> <a href="images/digimon-adventure-cathode-tamer/title-menus/f000624.png"><img src="images/digimon-adventure-cathode-tamer/title-menus/f000624.png" width="224" alt="Digimon Adventure: Cathode Tamer screenshot"></a> <a href="images/digimon-adventure-cathode-tamer/title-menus/f001216.png"><img src="images/digimon-adventure-cathode-tamer/title-menus/f001216.png" width="224" alt="Digimon Adventure: Cathode Tamer screenshot"></a> <a href="images/digimon-adventure-cathode-tamer/title-menus/f001280.png"><img src="images/digimon-adventure-cathode-tamer/title-menus/f001280.png" width="224" alt="Digimon Adventure: Cathode Tamer screenshot"></a> <a href="images/digimon-adventure-cathode-tamer/title-menus/f003710.png"><img src="images/digimon-adventure-cathode-tamer/title-menus/f003710.png" width="224" alt="Digimon Adventure: Cathode Tamer screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 9 pictures: [screenshot gallery](Digimon-Adventure-Cathode-Tamer-Screenshots).

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. Both emulators ran the same code in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **Code analysis:** our Ghidra analysis of this ROM currently identifies 539 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `0600` (held, 2 bytes), `0604` (held, 1 byte), `0605` (held, 1 byte), `0606` (changed, 1 byte), `0607` (changed, 1 byte), `0608` (held|changed, 1 byte), `0609` (held|changed, 1 byte), `0a42` (changed, 1 byte), `0a43` (changed, 1 byte), `0a44` (held, 1 byte), `0a45` (held, 1 byte), `0a46` (held|changed, 1 byte), `0a47` (held|changed, 1 byte), `10a42` (changed, 1 byte), `10a43` (changed, 1 byte), `10a44` (held, 1 byte), `10a45` (held, 1 byte), `10a46` (held|changed, 1 byte), `10a47` (held|changed, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 2 MB (16 Mbit), Bandai 2001 mapper; SHA-1 `0b54cc1d350ab92c42ce8214784389b994562bf6`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games).
