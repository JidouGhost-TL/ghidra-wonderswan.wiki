# Cardcaptor Sakura: Sakura to Fushigi na Clow Card

**Japanese title:** カードキャプターさくら 〜さくらとふしぎなクロウカード〜（かーどきゃぷたーさくら さくらとふしぎなくろうかーど）

<a href="images/cardcaptor-sakura-sakura-to-fushigi-na-clow-card/title-menus/f000772.png"><img src="images/cardcaptor-sakura-sakura-to-fushigi-na-clow-card/title-menus/f000772.png" width="224" alt="Cardcaptor Sakura: Sakura to Fushigi na Clow Card screenshot"></a>

**Cardcaptor Sakura: Sakura to Fushigi na Clow Card** (Japanese: カードキャプターさくら 〜さくらとふしぎなクロウカード〜) is a WonderSwan game. **Release:** Japan: 2 December 1999. It was probably developed by SIMS and published by Bandai. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `39e9a897b681b2c326b052827d7c534f22290286`).

**What's documented here:** a map of the save data; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Save data](#save-data) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/cardcaptor-sakura-sakura-to-fushigi-na-clow-card/opening/f000624.png"><img src="images/cardcaptor-sakura-sakura-to-fushigi-na-clow-card/opening/f000624.png" width="224" alt="Cardcaptor Sakura: Sakura to Fushigi na Clow Card screenshot"></a> <a href="images/cardcaptor-sakura-sakura-to-fushigi-na-clow-card/opening/f001202.png"><img src="images/cardcaptor-sakura-sakura-to-fushigi-na-clow-card/opening/f001202.png" width="224" alt="Cardcaptor Sakura: Sakura to Fushigi na Clow Card screenshot"></a> <a href="images/cardcaptor-sakura-sakura-to-fushigi-na-clow-card/opening/f001524.png"><img src="images/cardcaptor-sakura-sakura-to-fushigi-na-clow-card/opening/f001524.png" width="224" alt="Cardcaptor Sakura: Sakura to Fushigi na Clow Card screenshot"></a> <a href="images/cardcaptor-sakura-sakura-to-fushigi-na-clow-card/opening/f002396.png"><img src="images/cardcaptor-sakura-sakura-to-fushigi-na-clow-card/opening/f002396.png" width="224" alt="Cardcaptor Sakura: Sakura to Fushigi na Clow Card screenshot"></a> <a href="images/cardcaptor-sakura-sakura-to-fushigi-na-clow-card/opening/f002576.png"><img src="images/cardcaptor-sakura-sakura-to-fushigi-na-clow-card/opening/f002576.png" width="224" alt="Cardcaptor Sakura: Sakura to Fushigi na Clow Card screenshot"></a> <a href="images/cardcaptor-sakura-sakura-to-fushigi-na-clow-card/opening/f002834.png"><img src="images/cardcaptor-sakura-sakura-to-fushigi-na-clow-card/opening/f002834.png" width="224" alt="Cardcaptor Sakura: Sakura to Fushigi na Clow Card screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 15 pictures: [screenshot gallery](Cardcaptor-Sakura-Sakura-to-Fushigi-na-Clow-Card-Screenshots).

## Save data


Save blocks seen being loaded or saved (where they sit in save memory, and the [RAM address](Glossary#addresses-c0002837-0x0500-0x32078a) they are copied to):

- SRAM 0x7003-0x7068 (102 bytes) <-> RAM 0x1000
- SRAM 0x7153-0x7166 (20 bytes) <-> RAM 0x1000

**Checksum:** It uses CRC-16/KERMIT (reflected polynomial 0x1021, initial value 0, via the table routine at d000:0530) computed over the record from byte 1 through the end tag (length, payload, 03), with the result stored low byte first. Verified by recomputing it over real saves made by playing.

**What the save holds:** 38 fields are mapped, including working memory, diary record tag, diary payload length, money, derived value A, derived value B, captured cards, month, day, weekday, week counter, diary end tag, diary checksum, diary record and more.

**How to save and load:**

- The game saves only when you choose to: on the daily screen ("今日はなにをするんや?") pick the diary icon, choose 日記1, 日記2 or 日記3 and answer はい.
- There are three diary slots; each shows the saved date and how many Clow Cards you had.
- Saving also updates a shared card album and settings, kept separately from the three diaries.
- To load, pick 日記 on the title screen (it appears after your first save and the cursor starts on it), then choose a diary.

**Save file made by playing** (a real save, made the normal way and checked by switching the game off and on): [cartridge SRAM (32,768 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/saves/cardcaptor-sakura-sakura-to-fushigi-na-clow-card/cardcaptor-sakura-sakura-to-fushigi-na-clow-card.sram). Load it as the game's save memory in your emulator or flash cart; it is a raw copy, the same size as the chip.

**Detailed map of the saved fields traced so far: [Cardcaptor Sakura: Sakura to Fushigi na Clow Card save map](Cardcaptor-Sakura-Sakura-to-Fushigi-na-Clow-Card-Save-map)**

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **Code analysis:** our Ghidra analysis of this ROM currently identifies 243 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `0600` (held, 2 bytes), `0604` (held, 1 byte), `0605` (held, 1 byte), `0606` (changed, 1 byte), `0607` (changed, 1 byte), `0608` (held|changed, 1 byte), `0609` (held|changed, 1 byte), `0ad4` (changed, 1 byte), `0ad5` (changed, 1 byte), `0ad6` (held, 1 byte), `0ad7` (held, 1 byte), `0ad8` (held|changed, 1 byte), `0ad9` (held|changed, 1 byte), `10ad4` (changed, 1 byte), `10ad5` (changed, 1 byte), `10ad6` (held, 1 byte), `10ad7` (held, 1 byte), `10ad8` (held|changed, 1 byte), `10ad9` (held|changed, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 2 MB (16 Mbit), Bandai 2001 mapper; SHA-1 `39e9a897b681b2c326b052827d7c534f22290286`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games).
