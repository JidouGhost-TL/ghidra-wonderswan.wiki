# Naruto: Konoha Ninpouchou

**Japanese title:** NARUTO -ナルト- 木ノ葉忍法帖（なると このはにんぽうちょう）

<a href="images/naruto-konoha-ninpouchou/title-menus/f000664.png"><img src="images/naruto-konoha-ninpouchou/title-menus/f000664.png" width="224" alt="Naruto: Konoha Ninpouchou screenshot"></a>

**Naruto: Konoha Ninpouchou** (Japanese: NARUTO -ナルト- 木ノ葉忍法帖) is a WonderSwan Color game. **Release:** Japan: 27 March 2003. It was developed by Bec and published by Bandai. The cartridge header declares battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `dbaa50fd56e69e72fdfe49362ef5fe4437d66667`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/naruto-konoha-ninpouchou/opening/f000732.png"><img src="images/naruto-konoha-ninpouchou/opening/f000732.png" width="224" alt="Naruto: Konoha Ninpouchou screenshot"></a> <a href="images/naruto-konoha-ninpouchou/opening/f001452.png"><img src="images/naruto-konoha-ninpouchou/opening/f001452.png" width="224" alt="Naruto: Konoha Ninpouchou screenshot"></a> <a href="images/naruto-konoha-ninpouchou/opening/f002172.png"><img src="images/naruto-konoha-ninpouchou/opening/f002172.png" width="224" alt="Naruto: Konoha Ninpouchou screenshot"></a> <a href="images/naruto-konoha-ninpouchou/opening/f002326.png"><img src="images/naruto-konoha-ninpouchou/opening/f002326.png" width="224" alt="Naruto: Konoha Ninpouchou screenshot"></a> <a href="images/naruto-konoha-ninpouchou/opening/f002498.png"><img src="images/naruto-konoha-ninpouchou/opening/f002498.png" width="224" alt="Naruto: Konoha Ninpouchou screenshot"></a> <a href="images/naruto-konoha-ninpouchou/opening/f002572.png"><img src="images/naruto-konoha-ninpouchou/opening/f002572.png" width="224" alt="Naruto: Konoha Ninpouchou screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 49 pictures: [screenshot gallery](Naruto-Konoha-Ninpouchou-Screenshots).

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - System: SDK boot code (shows the 'colour-only' warning screen when a WonderSwan Color game is started on a monochrome WonderSwan); graphics for the colour-only warning screen (tile set used by the monochrome fallback); graphics for the colour-only warning screen (screen layout plus the later tile set).

<details><summary>Library routines found in this ROM (1)</summary>

| Routine | ROM offset |
|---|---|
| sdk_display_mono_fallback | 0x3e0db5 |

</details>

- **Code analysis:** work in progress; 296 functions identified so far. How much of the game's code that covers is not known yet.
- **Button state in RAM:** `028f` (latched, 2 bytes), `0291` (latched, 1 byte), `0292` (latched, 1 byte), `0293` (latched, 1 byte), `0294` (latched, 1 byte), `0295` (latched, 1 byte), `0296` (latched, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 4 MiB (32 Mbit), Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `dbaa50fd56e69e72fdfe49362ef5fe4437d66667`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [3](https://gamefaqs.gamespot.com/wsc/583210-naruto-konoha-ninpouchou) [4](https://vgmdb.net/release/22346) [5](https://howlongtobeat.com/game/60713).
