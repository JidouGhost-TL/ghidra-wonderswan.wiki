# Digimon Tamers: Digimon Medley

**Japanese title:** デジモンテイマーズ デジモンメドレー（でじもんていまーず でじもんめどれー）

<a href="images/digimon-tamers-digimon-medley/title-menus/f000276.png"><img src="images/digimon-tamers-digimon-medley/title-menus/f000276.png" width="224" alt="Digimon Tamers: Digimon Medley screenshot"></a>

**Digimon Tamers: Digimon Medley** (Japanese: デジモンテイマーズ デジモンメドレー) is a WonderSwan Color game. **Release:** Japan: 12 July 2001. It was developed by Shade and published by Bandai. The cartridge header declares [EEPROM](Glossary#eeprom) on the cartridge (2 KB). This page documents one cartridge version. **Version:** Japan, revision 1 ([retail ROM](Glossary#retail-rom) SHA-1 `6c5a2dc7e231ebd278fe22bb7f01b1a7cc3785d6`).

**What's documented here:** developer leftovers found in the code; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Hidden features and debug menus](#hidden-features-and-debug-menus) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/digimon-tamers-digimon-medley/opening/f000062.png"><img src="images/digimon-tamers-digimon-medley/opening/f000062.png" width="224" alt="Digimon Tamers: Digimon Medley screenshot"></a> <a href="images/digimon-tamers-digimon-medley/title-menus/f000276.png"><img src="images/digimon-tamers-digimon-medley/title-menus/f000276.png" width="224" alt="Digimon Tamers: Digimon Medley screenshot"></a> <a href="images/digimon-tamers-digimon-medley/title-menus/f000464.png"><img src="images/digimon-tamers-digimon-medley/title-menus/f000464.png" width="224" alt="Digimon Tamers: Digimon Medley screenshot"></a> <a href="images/digimon-tamers-digimon-medley/title-menus/f000706.png"><img src="images/digimon-tamers-digimon-medley/title-menus/f000706.png" width="224" alt="Digimon Tamers: Digimon Medley screenshot"></a> <a href="images/digimon-tamers-digimon-medley/title-menus/f001272.png"><img src="images/digimon-tamers-digimon-medley/title-menus/f001272.png" width="224" alt="Digimon Tamers: Digimon Medley screenshot"></a> <a href="images/digimon-tamers-digimon-medley/title-menus/f001342.png"><img src="images/digimon-tamers-digimon-medley/title-menus/f001342.png" width="224" alt="Digimon Tamers: Digimon Medley screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 24 pictures: [screenshot gallery](Digimon-Tamers-Digimon-Medley-Screenshots).

## Hidden features and debug menus

### Unconfirmed leads

Lead only, not a usable feature. A working route has not been documented; these entries do not count toward feature totals or labels.

- **Cheat code** (not reachable yet; lead only)
- **Debug menu** (2 leads) (not reachable yet; lead only)

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Sound: sound data (a set of twelve built-in instrument waveforms).
- **Code analysis:** work in progress; 313 functions identified so far. How much of the game's code that covers is not known yet.
- **Button state in RAM:** `1f92` (held, 2 bytes), `1f94` (held, 1 byte), `1f95` (held, 1 byte), `1f96` (held, 1 byte), `1f97` (held, 1 byte); bit values (hex): 1=X1, 2=X2, 4=X3, 8=X4, 10=Y1, 20=Y2, 40=Y3, 80=Y4, 200=START, 400=A, 800=B.
- **ROM:** 4 MiB (32 Mbit), Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `6c5a2dc7e231ebd278fe22bb7f01b1a7cc3785d6`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [3](https://de.wikipedia.org/wiki/Liste_der_WonderSwan-Spiele) [4](https://thegamesdb.net/game.php?id=27701).
