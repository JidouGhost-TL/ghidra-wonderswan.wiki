# Kaze no Klonoa: Moonlight Museum

**Japanese title:** 風のクロノア ムーンライトミュージアム（かぜのくろのあ むーんらいとみゅーじあむ）

<a href="images/kaze-no-klonoa-moonlight-museum/title-menus/f000654.png"><img src="images/kaze-no-klonoa-moonlight-museum/title-menus/f000654.png" width="224" alt="Kaze no Klonoa: Moonlight Museum screenshot"></a>

**Kaze no Klonoa: Moonlight Museum** (Japanese: 風のクロノア ムーンライトミュージアム) is a WonderSwan game. **Release:** Japan: 20 May 1999. It was developed by Namco and published by Bandai. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (8 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `207a3ceb9a09eabca6e455deeb7035e7e04c9795`).

**What's documented here:** a map of the save data; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Save data](#save-data) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/kaze-no-klonoa-moonlight-museum/opening/f000126.png"><img src="images/kaze-no-klonoa-moonlight-museum/opening/f000126.png" width="224" alt="Kaze no Klonoa: Moonlight Museum screenshot"></a> <a href="images/kaze-no-klonoa-moonlight-museum/opening/f000386.png"><img src="images/kaze-no-klonoa-moonlight-museum/opening/f000386.png" width="224" alt="Kaze no Klonoa: Moonlight Museum screenshot"></a> <a href="images/kaze-no-klonoa-moonlight-museum/opening/f000478.png"><img src="images/kaze-no-klonoa-moonlight-museum/opening/f000478.png" width="224" alt="Kaze no Klonoa: Moonlight Museum screenshot"></a> <a href="images/kaze-no-klonoa-moonlight-museum/title-menus/f000654.png"><img src="images/kaze-no-klonoa-moonlight-museum/title-menus/f000654.png" width="224" alt="Kaze no Klonoa: Moonlight Museum screenshot"></a> <a href="images/kaze-no-klonoa-moonlight-museum/title-menus/f000748.png"><img src="images/kaze-no-klonoa-moonlight-museum/title-menus/f000748.png" width="224" alt="Kaze no Klonoa: Moonlight Museum screenshot"></a> <a href="images/kaze-no-klonoa-moonlight-museum/title-menus/f001956.png"><img src="images/kaze-no-klonoa-moonlight-museum/title-menus/f001956.png" width="224" alt="Kaze no Klonoa: Moonlight Museum screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 11 pictures: [screenshot gallery](Kaze-no-Klonoa-Moonlight-Museum-Screenshots).

## Save data


Save blocks seen being loaded or saved (where they sit in save memory, and the [RAM address](Glossary#addresses-c0002837-0x0500-0x32078a) they are copied to):

- SRAM 0x42-0x61 (32 bytes) <-> RAM 0x13e0
- SRAM 0x82-0xbd (60 bytes) <-> RAM 0x1480
- SRAM 0xc2-0xfd (60 bytes) <-> RAM 0x1480
- SRAM 0x102-0x13d (60 bytes) <-> RAM 0x1480
- SRAM 0x142-0x17d (60 bytes) <-> RAM 0x1480
- built-in EEPROM 0xc-0x17 (12 bytes) <-> RAM 0x12ca

**Checksum:** None. The loader at 4000:F302 copies the blocks without checking them; the only checks are the "KLONOA " signature at 4000:F2BE, which wipes 0008-01FF on a mismatch, and the FEFE block markers.

**What the save holds:** 48 fields are mapped, including signature, mid-vision marker, lives, lives copy, vision number, file slot, current-game marker, file number, progress, lives carried, game key.

**How to save and load:**

- There is no save command during play: entering a vision and losing a life save automatically, so you can resume that vision later.
- At the title screen, "ビジョンのとちゅうから" (continue from the middle of the vision) appears when a vision is in progress and restarts it with the lives you had left. A game over removes that choice.
- Progress between visions (dream stones, unlocked visions, lives, best times) is kept on one of three game files, written from the game's file-save screen and picked again from the file screen.
- On a blank cartridge only "はじめから" (new game) is offered.

**Save file made by playing** (a real save, made the normal way and checked by switching the game off and on): [cartridge SRAM (32,768 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/saves/kaze-no-klonoa-moonlight-museum/kaze-no-klonoa-moonlight-museum.sram), [console's built-in EEPROM (128 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/saves/kaze-no-klonoa-moonlight-museum/kaze-no-klonoa-moonlight-museum.ieep). Load it as the game's save memory in your emulator or flash cart; it is a raw copy, the same size as the chip.

**Detailed map of the saved fields traced so far: [Kaze no Klonoa: Moonlight Museum save map](Kaze-no-Klonoa-Moonlight-Museum-Save-map)**

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. Possible cause of the difference: interrupt timing. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Save (EEPROM): SDK save library (reads a word from the WonderSwan's built-in EEPROM (monochrome-mode version)); SDK save library (standard build) (writes a word to the WonderSwan's built-in EEPROM).

<details><summary>Library routines found in this ROM (5)</summary>

| Routine | ROM offset |
|---|---|
| ws_eeprom_read_word_internal | 0x04eb82 |
| ws_eeprom_write_word_internal | 0x04ebaf |
| sdk_ieep_registry_find | 0x04ea06 |
| sdk_ieep_registry_pick_slot | 0x04eac8 |
| sdk_ieep_registry_update_rank | 0x04ea31 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 225 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `1388` (held, 2 bytes), `138a` (held, 2 bytes), `138c` (just pressed, 2 bytes); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 1 MB (8 Mbit), Bandai 2001 mapper; SHA-1 `207a3ceb9a09eabca6e455deeb7035e7e04c9795`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games) [3](https://gamefaqs.gamespot.com/-/562921-) [4](https://en.wikipedia.org/wiki/Klonoa:_Moonlight_Museum) [5](https://www.mobygames.com/game/21556/kaze-no-klonoa-moonlight-museum/releases/).
