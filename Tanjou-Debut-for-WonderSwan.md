# Tanjou Debut for WonderSwan

**Japanese title:** 誕生 〜Debut〜 for ワンダースワン（たんじょう でびゅー ふぉー わんだーすわん）

<a href="images/tanjou-debut-for-wonderswan/title-menus/f000172.png"><img src="images/tanjou-debut-for-wonderswan/title-menus/f000172.png" width="224" alt="Tanjou Debut for WonderSwan screenshot"></a>

**Tanjou Debut for WonderSwan** (Japanese: 誕生 〜Debut〜 for ワンダースワン) is a WonderSwan game. **Release:** Japan: 24 February 2000. It was probably developed and published by Bandai Visual. The cartridge header declares battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan, revision 1 ([retail ROM](Glossary#retail-rom) SHA-1 `2f35d250b8ddeb98ca3a2704a4ad85713f4c71b0`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/tanjou-debut-for-wonderswan/opening/f000054.png"><img src="images/tanjou-debut-for-wonderswan/opening/f000054.png" width="224" alt="Tanjou Debut for WonderSwan screenshot"></a> <a href="images/tanjou-debut-for-wonderswan/opening/f000230.png"><img src="images/tanjou-debut-for-wonderswan/opening/f000230.png" width="224" alt="Tanjou Debut for WonderSwan screenshot"></a> <a href="images/tanjou-debut-for-wonderswan/opening/f000406.png"><img src="images/tanjou-debut-for-wonderswan/opening/f000406.png" width="224" alt="Tanjou Debut for WonderSwan screenshot"></a> <a href="images/tanjou-debut-for-wonderswan/title-menus/f000172.png"><img src="images/tanjou-debut-for-wonderswan/title-menus/f000172.png" width="224" alt="Tanjou Debut for WonderSwan screenshot"></a> <a href="images/tanjou-debut-for-wonderswan/title-menus/f000652.png"><img src="images/tanjou-debut-for-wonderswan/title-menus/f000652.png" width="224" alt="Tanjou Debut for WonderSwan screenshot"></a> <a href="images/tanjou-debut-for-wonderswan/title-menus/f000772.png"><img src="images/tanjou-debut-for-wonderswan/title-menus/f000772.png" width="224" alt="Tanjou Debut for WonderSwan screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 39 pictures: [screenshot gallery](Tanjou-Debut-for-WonderSwan-Screenshots).

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START). Its code checks X1, X2, X3, X4, A, B individually; Y1, Y2, Y3, Y4, START are read but no individual check for them was found.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; initialises/resets the sound system (clears all tracks, sets hardware defaults)); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (2)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x1f9a94 |
| sdk_sound_update_channel_mask | 0x1f97d6 |

</details>

- **Code analysis:** work in progress; 237 functions identified so far. How much of the game's code that covers is not known yet.
- **Button state in RAM:** `0206` (just pressed, 2 bytes), `0208` (held, 2 bytes), `020a` (previous frame, 2 bytes), `020c` (other, 2 bytes), `020e` (other, 2 bytes), `0210` (other, 2 bytes); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 2 MiB (16 Mbit), Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `2f35d250b8ddeb98ca3a2704a4ad85713f4c71b0`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games) [3](https://gamefaqs.gamespot.com/fmtowns/130066-tanjou-debut/data).
