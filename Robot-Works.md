# Robot Works

**Japanese title:** ロボットワークス（ろぼっとわーくす） *(from one source; not confirmed by a second)*

<a href="images/robot-works/title-menus/f000962.png"><img src="images/robot-works/title-menus/f000962.png" width="224" alt="Robot Works screenshot"></a>

**Robot Works** (Japanese: ロボットワークス) is a WonderSwan game. **Release:** Japan: 2000 (date not certain). It was probably developed and published by Bandai. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `4d4d4a3fde6b1dbbc8f008fbd035fb59624dfba7`).

**What's documented here:** how its code entry works; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Passwords and codes](#passwords-and-codes) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/robot-works/opening/f000088.png"><img src="images/robot-works/opening/f000088.png" width="224" alt="Robot Works screenshot"></a> <a href="images/robot-works/opening/f004186.png"><img src="images/robot-works/opening/f004186.png" width="224" alt="Robot Works screenshot"></a> <a href="images/robot-works/opening/f010986.png"><img src="images/robot-works/opening/f010986.png" width="224" alt="Robot Works screenshot"></a> <a href="images/robot-works/title-menus/f000502.png"><img src="images/robot-works/title-menus/f000502.png" width="224" alt="Robot Works screenshot"></a> <a href="images/robot-works/title-menus/f000682.png"><img src="images/robot-works/title-menus/f000682.png" width="224" alt="Robot Works screenshot"></a> <a href="images/robot-works/title-menus/f000888.png"><img src="images/robot-works/title-menus/f000888.png" width="224" alt="Robot Works screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 9 pictures: [screenshot gallery](Robot-Works-Screenshots).

## Passwords and codes

Status labels are explained on the [Passwords](Passwords) page.

### Possible code entry (unconfirmed)

No working codes are known yet; the entry screen was found in the game code.

**Where to enter:**

1. Route not recorded

**Keyboard:** not recorded

**Confirming:** not recorded

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Save (EEPROM): SDK save library (reads a word from the WonderSwan's built-in EEPROM (monochrome-mode version)); SDK save library (standard build) (unlocks the cartridge save EEPROM for writing (write-enable); reads a word from the save EEPROM in the cartridge; writes a word to the save EEPROM in the cartridge; writes a word to the WonderSwan's built-in EEPROM).
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick)); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (6)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x0408bc |
| ws_eeprom_read_word_internal | 0x0e526a |
| ws_eeprom_write_word_internal | 0x0e5297 |
| ws_eeprom_read_word | 0x0e5335 |
| ws_eeprom_write_word | 0x0e53db |
| ws_eeprom_write_unlock | 0x0e52d9 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 130 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `0b0e` (held, 2 bytes), `0b10` (just pressed, 2 bytes), `0b13` (auto-repeat, 1 byte), `0b15` (latched, 1 byte); bit values (hex): 2=START, 4=A, 8=B, 10=Y1, 20=Y2, 40=Y3, 80=Y4, 100=X1, 200=X2, 400=X3, 800=X4.
- **ROM:** 1 MB (8 Mbit), Bandai 2003 mapper; SHA-1 `4d4d4a3fde6b1dbbc8f008fbd035fb59624dfba7`.
- **Sources** for the release date and developer: [1](https://gamefaqs.gamespot.com/wonderswan/618217-robot-works/data) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games) [3](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧).
