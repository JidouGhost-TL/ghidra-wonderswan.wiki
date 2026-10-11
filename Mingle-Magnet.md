# Mingle Magnet

**Japanese title:** ミングルマグネット（みんぐるまぐねっと）

<a href="images/mingle-magnet/title-menus/f000182.png"><img src="images/mingle-magnet/title-menus/f000182.png" width="144" alt="Mingle Magnet screenshot"></a>

**Mingle Magnet** (Japanese: ミングルマグネット) is a WonderSwan game. **Release:** Japan: 2 November 1999. It was probably developed by HAL Corporation and published by HAL. The cartridge header declares no save memory. This page documents one cartridge version. **Version:** Japan, English and Japanese text, revision 1 ([retail ROM](Glossary#retail-rom) SHA-1 `c7230ef709f6ceaef9a220541c8cdc05c0cd549f`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/mingle-magnet/title-menus/f000182.png"><img src="images/mingle-magnet/title-menus/f000182.png" width="144" alt="Mingle Magnet screenshot"></a> <a href="images/mingle-magnet/title-menus/f000364.png"><img src="images/mingle-magnet/title-menus/f000364.png" width="144" alt="Mingle Magnet screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 6 pictures: [screenshot gallery](Mingle-Magnet-Screenshots).

## Link play

Two players can play against each other with two consoles and a link cable.
**Tested with two consoles:** linked play works in the ghidra-wonderswan emulator (two emulated consoles connected by an emulated cable). These tests used prepared input; this is not a live two-player emulator setup.

Screenshots from the two-console test:

<table>
<tr><td valign="top"><a href="images/mingle-magnet/link-play/consoleA.png"><img src="images/mingle-magnet/link-play/consoleA.png" width="224" alt="Console A: its board ends with YOU LOSE"></a><br><sub>Console A: its board ends with YOU LOSE</sub></td><td valign="top"><a href="images/mingle-magnet/link-play/consoleB.png"><img src="images/mingle-magnet/link-play/consoleB.png" width="224" alt="Console B: its board is still in play, and it is told YOU WIN"></a><br><sub>Console B: its board is still in play, and it is told YOU WIN</sub></td></tr>
</table>


## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Save (EEPROM): SDK save library (reads a word from the WonderSwan's built-in EEPROM (monochrome-mode version)); SDK save library (standard build) (writes a word to the WonderSwan's built-in EEPROM).
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); stops sampled voice playback); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (7)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x020819 |
| sdk_sound_stop_voice | 0x020b4e |
| ws_eeprom_read_word_internal | 0x002652 |
| ws_eeprom_write_word_internal | 0x00267f |
| sdk_ieep_registry_find | 0x0024d6 |
| sdk_ieep_registry_pick_slot | 0x002598 |
| sdk_ieep_registry_update_rank | 0x002501 |

</details>

- **Code analysis:** work in progress; 46 functions identified so far. How much of the game's code that covers is not known yet.
- **Button state in RAM:** `14ae` (held, 2 bytes), `14b2` (just pressed, 2 bytes), `14ba` (just pressed, 1 byte), `14bb` (just pressed, 1 byte), `14be` (just pressed, 1 byte), `14bf` (just pressed, 1 byte), `1506` (just pressed, 1 byte), `1507` (just pressed, 1 byte), `1718` (just pressed, 1 byte), `1719` (just pressed, 1 byte), `1726` (just pressed, 1 byte), `1727` (just pressed, 1 byte), `1734` (just pressed, 1 byte), `1735` (just pressed, 1 byte), `1742` (just pressed, 1 byte), `1743` (just pressed, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 512 KiB (4 Mbit), Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `c7230ef709f6ceaef9a220541c8cdc05c0cd549f`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games).
