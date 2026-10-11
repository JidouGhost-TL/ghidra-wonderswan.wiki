# Cardcaptor Sakura: Sakura to Fushigi na Clow Card

**Japanese title:** カードキャプターさくら 〜さくらとふしぎなクロウカード〜（かーどきゃぷたーさくら さくらとふしぎなくろうかーど）

<a href="images/cardcaptor-sakura-sakura-to-fushigi-na-clow-card/title-menus/f000772.png"><img src="images/cardcaptor-sakura-sakura-to-fushigi-na-clow-card/title-menus/f000772.png" width="224" alt="Cardcaptor Sakura: Sakura to Fushigi na Clow Card screenshot"></a>

**Cardcaptor Sakura: Sakura to Fushigi na Clow Card** (Japanese: カードキャプターさくら 〜さくらとふしぎなクロウカード〜) is a WonderSwan game. **Release:** Japan: 2 December 1999. It was probably developed by SIMS and published by Bandai. The cartridge header declares battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `39e9a897b681b2c326b052827d7c534f22290286`).

**What's documented here:** a sample save file and the full save format, with C structs and a parser; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Save data](#save-data) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/cardcaptor-sakura-sakura-to-fushigi-na-clow-card/opening/f000624.png"><img src="images/cardcaptor-sakura-sakura-to-fushigi-na-clow-card/opening/f000624.png" width="224" alt="Cardcaptor Sakura: Sakura to Fushigi na Clow Card screenshot"></a> <a href="images/cardcaptor-sakura-sakura-to-fushigi-na-clow-card/opening/f001202.png"><img src="images/cardcaptor-sakura-sakura-to-fushigi-na-clow-card/opening/f001202.png" width="224" alt="Cardcaptor Sakura: Sakura to Fushigi na Clow Card screenshot"></a> <a href="images/cardcaptor-sakura-sakura-to-fushigi-na-clow-card/opening/f001524.png"><img src="images/cardcaptor-sakura-sakura-to-fushigi-na-clow-card/opening/f001524.png" width="224" alt="Cardcaptor Sakura: Sakura to Fushigi na Clow Card screenshot"></a> <a href="images/cardcaptor-sakura-sakura-to-fushigi-na-clow-card/opening/f002396.png"><img src="images/cardcaptor-sakura-sakura-to-fushigi-na-clow-card/opening/f002396.png" width="224" alt="Cardcaptor Sakura: Sakura to Fushigi na Clow Card screenshot"></a> <a href="images/cardcaptor-sakura-sakura-to-fushigi-na-clow-card/opening/f002576.png"><img src="images/cardcaptor-sakura-sakura-to-fushigi-na-clow-card/opening/f002576.png" width="224" alt="Cardcaptor Sakura: Sakura to Fushigi na Clow Card screenshot"></a> <a href="images/cardcaptor-sakura-sakura-to-fushigi-na-clow-card/opening/f002834.png"><img src="images/cardcaptor-sakura-sakura-to-fushigi-na-clow-card/opening/f002834.png" width="224" alt="Cardcaptor Sakura: Sakura to Fushigi na Clow Card screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 47 pictures: [screenshot gallery](Cardcaptor-Sakura-Sakura-to-Fushigi-na-Clow-Card-Screenshots).

## Save data

**Detailed save map:** [Cardcaptor Sakura: Sakura to Fushigi na Clow Card save map](Cardcaptor-Sakura-Sakura-to-Fushigi-na-Clow-Card-Save-map): every field, where it sits and what it means.

**Save format files:** [save.h](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/cardcaptor-sakura-sakura-to-fushigi-na-clow-card/save.h) (C structs of the whole save, every field commented) and [parse_save.py](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/cardcaptor-sakura-sakura-to-fushigi-na-clow-card/parse_save.py) (Python 3.11+, no dependencies: `python3 parse_save.py <save file>` prints every field as JSON and checks the checksums; `--fix <in> <out>` rewrites the checksums after an edit). Licence: MIT OR Apache-2.0.

**Sample save file:** [cartridge SRAM (32,768 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/saves/cardcaptor-sakura-sakura-to-fushigi-na-clow-card/cardcaptor-sakura-sakura-to-fushigi-na-clow-card.sram). A real save, made by playing the game the normal way and checked by switching the game off and on. Load it as the game's save memory in your emulator or flash cart; it is a raw copy, the same size as the chip.

**How to save and load:**

- On the daily screen ("What will you do today?") pick the diary icon, choose diary 1, 2 or 3, and answer yes.
- Each diary shows its saved date and how many Clow Cards you held.
- Saving also updates a shared card album and your settings, stored separately from the diaries.
- To continue, pick Diary on the title screen (it appears after your first save, with the cursor already on it), then choose a diary.
- If the settings data is damaged, the game resets it to defaults and erases all three diaries.

The game's save code uses battery-backed SRAM on the cartridge.

Save blocks seen being loaded or saved (where they sit in save memory, and the [CPU address](Glossary#addresses-c0002837-0x0500-0x32078a) they are copied to):

- SRAM 0x7003-0x7068 (102 bytes) <-> SRAM window 0x10adc
- SRAM 0x7153-0x7166 (20 bytes) <-> SRAM window 0x10b4a

**Checksum:** Each record (3 diaries + settings) carries a CRC-16/KERMIT checksum (reflected poly 0x8408, init 0) computed over the length, payload and end tag, stored low byte first right after the 03 end tag; the checker d000:825e returns 1/2/3 for bad start tag/end tag/CRC. On a settings mismatch at boot (8000:622d) the game restores default settings, rewrites the settings record, and erases all three diaries; a diary with a bad checksum simply shows as empty and cannot be loaded. Verified by recomputing it over real saves made by playing.

**What the save holds:** 38 fields are mapped, including working memory, diary record tag, diary payload length, money, derived value A, derived value B, bought items, captured cards, ability stats 1-, stat, month, day, weekday, week counter and more.

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **Code analysis:** work in progress; 243 functions identified so far. How much of the game's code that covers is not known yet.
- **Button state in RAM:** `0600` (held, 2 bytes), `0604` (held, 1 byte), `0605` (held, 1 byte), `0606` (changed, 1 byte), `0607` (changed, 1 byte), `0608` (held|changed, 1 byte), `0609` (held|changed, 1 byte), `0ad4` (changed, 1 byte), `0ad5` (changed, 1 byte), `0ad6` (held, 1 byte), `0ad7` (held, 1 byte), `0ad8` (held|changed, 1 byte), `0ad9` (held|changed, 1 byte), `10ad4` (changed, 1 byte), `10ad5` (changed, 1 byte), `10ad6` (held, 1 byte), `10ad7` (held, 1 byte), `10ad8` (held|changed, 1 byte), `10ad9` (held|changed, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 2 MiB (16 Mbit), Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `39e9a897b681b2c326b052827d7c534f22290286`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games).
