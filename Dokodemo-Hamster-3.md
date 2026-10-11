# Dokodemo Hamster 3

**Japanese title:** どこでもハムスター3（どこでもはむすたー すりー）

**Dokodemo Hamster 3** (Japanese: どこでもハムスター3) is a WonderSwan Color game. **Release:** Japan: 14 December 2000. It was probably developed by Bec and published by Interbec. The cartridge header declares battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan, revision 2 ([retail ROM](Glossary#retail-rom) SHA-1 `66b4bd15ef67dc324736a1cc78d6aca335f03389`).

**What's documented here:** technical notes.

No hidden features, passwords or save format are documented for this game yet, and we have no screenshots of it yet.

Contents: [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **Code analysis:** work in progress; 36 functions identified so far. How much of the game's code that covers is not known yet.
- **Button state in RAM:** `05b2` (latched, 2 bytes), `05b4` (latched, 1 byte), `05b5` (latched, 1 byte), `05b6` (latched, 1 byte), `05b7` (latched, 1 byte), `05b8` (latched, 1 byte), `05b9` (latched, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 2 MiB (16 Mbit), Bandai 2003 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `66b4bd15ef67dc324736a1cc78d6aca335f03389`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [3](https://gamefaqs.gamespot.com/wsc/579968-dokodemo-hamster-3).
