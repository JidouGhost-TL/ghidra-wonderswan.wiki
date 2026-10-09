# Langrisser Millennium WS: The Last Century

**Japanese title:** ラングリッサーミレニアム WS 〜The Last Century〜（らんぐりっさーみれにあむ だぶりゅーえす ざ らすと せんちゅりー）

<a href="images/langrisser-millennium-ws-the-last-century/title-menus/f000328.png"><img src="images/langrisser-millennium-ws-the-last-century/title-menus/f000328.png" width="224" alt="Langrisser Millennium WS: The Last Century screenshot"></a>

**Langrisser Millennium WS: The Last Century** (Japanese: ラングリッサーミレニアム WS 〜The Last Century〜) is a WonderSwan game. **Release:** Japan: 9 March 2000. It was developed by C.P. Brain and published by Bandai. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan, revision 1 ([retail ROM](Glossary#retail-rom) SHA-1 `9fdf3f5821f2a4488139525fe49e87b23de4571f`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/langrisser-millennium-ws-the-last-century/opening/f000042.png"><img src="images/langrisser-millennium-ws-the-last-century/opening/f000042.png" width="224" alt="Langrisser Millennium WS: The Last Century screenshot"></a> <a href="images/langrisser-millennium-ws-the-last-century/opening/f001566.png"><img src="images/langrisser-millennium-ws-the-last-century/opening/f001566.png" width="224" alt="Langrisser Millennium WS: The Last Century screenshot"></a> <a href="images/langrisser-millennium-ws-the-last-century/opening/f003466.png"><img src="images/langrisser-millennium-ws-the-last-century/opening/f003466.png" width="224" alt="Langrisser Millennium WS: The Last Century screenshot"></a> <a href="images/langrisser-millennium-ws-the-last-century/opening/f003646.png"><img src="images/langrisser-millennium-ws-the-last-century/opening/f003646.png" width="224" alt="Langrisser Millennium WS: The Last Century screenshot"></a> <a href="images/langrisser-millennium-ws-the-last-century/opening/f004686.png"><img src="images/langrisser-millennium-ws-the-last-century/opening/f004686.png" width="224" alt="Langrisser Millennium WS: The Last Century screenshot"></a> <a href="images/langrisser-millennium-ws-the-last-century/opening/f004716.png"><img src="images/langrisser-millennium-ws-the-last-century/opening/f004716.png" width="224" alt="Langrisser Millennium WS: The Last Century screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 12 pictures: [screenshot gallery](Langrisser-Millennium-WS-The-Last-Century-Screenshots).

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; starts playback of a sampled voice clip stored in a ROM bank; initialises/resets the sound system (clears all tracks, sets hardware defaults); stops sampled voice playback); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (5)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x0f079d |
| sdk_sound_update_channel_mask | 0x0f0771 |
| sdk_sound_start_banked_voice | 0x0f0a33 |
| sdk_sound_init | 0x0f0022 |
| sdk_sound_stop_voice | 0x0f0ab0 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 172 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `0cf8` (held, 2 bytes), `0cfa` (just pressed, 2 bytes); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 1 MB (8 Mbit), Bandai 2001 mapper; SHA-1 `9fdf3f5821f2a4488139525fe49e87b23de4571f`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://gamefaqs.gamespot.com/games/company/7237-bandai) [3](https://www.mobygames.com/game/140157/langrisser-millennium-ws-the-last-century/releases/) [4](https://www.giantbomb.com/langrisser-millennium-ws-the-last-century/3030-44185/releases/) [5](https://en.wikipedia.org/wiki/List_of_WonderSwan_games) [6](http://gdri.smspower.org/wiki/index.php/C.P._Brain).
