# Kaze no Klonoa: Moonlight Museum

**Japanese title:** 風のクロノア ムーンライトミュージアム（かぜのくろのあ むーんらいとみゅーじあむ）

<a href="images/kaze-no-klonoa-moonlight-museum/title-menus/f000654.png"><img src="images/kaze-no-klonoa-moonlight-museum/title-menus/f000654.png" width="224" alt="Kaze no Klonoa: Moonlight Museum screenshot"></a>

**Kaze no Klonoa: Moonlight Museum** (Japanese: 風のクロノア ムーンライトミュージアム) is a WonderSwan game. **Release:** Japan: 20 May 1999. It was developed by Namco and published by Bandai. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (8 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `207a3ceb9a09eabca6e455deeb7035e7e04c9795`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/kaze-no-klonoa-moonlight-museum/opening/f000126.png"><img src="images/kaze-no-klonoa-moonlight-museum/opening/f000126.png" width="224" alt="Kaze no Klonoa: Moonlight Museum screenshot"></a> <a href="images/kaze-no-klonoa-moonlight-museum/opening/f000386.png"><img src="images/kaze-no-klonoa-moonlight-museum/opening/f000386.png" width="224" alt="Kaze no Klonoa: Moonlight Museum screenshot"></a> <a href="images/kaze-no-klonoa-moonlight-museum/opening/f000478.png"><img src="images/kaze-no-klonoa-moonlight-museum/opening/f000478.png" width="224" alt="Kaze no Klonoa: Moonlight Museum screenshot"></a> <a href="images/kaze-no-klonoa-moonlight-museum/title-menus/f000654.png"><img src="images/kaze-no-klonoa-moonlight-museum/title-menus/f000654.png" width="224" alt="Kaze no Klonoa: Moonlight Museum screenshot"></a> <a href="images/kaze-no-klonoa-moonlight-museum/title-menus/f000748.png"><img src="images/kaze-no-klonoa-moonlight-museum/title-menus/f000748.png" width="224" alt="Kaze no Klonoa: Moonlight Museum screenshot"></a> <a href="images/kaze-no-klonoa-moonlight-museum/title-menus/f001956.png"><img src="images/kaze-no-klonoa-moonlight-museum/title-menus/f001956.png" width="224" alt="Kaze no Klonoa: Moonlight Museum screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 11 pictures: [screenshot gallery](Kaze-no-Klonoa-Moonlight-Museum-Screenshots).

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
