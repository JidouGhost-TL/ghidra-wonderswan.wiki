# Fever: Sankyo Koushiki Pachinko Simulation for WonderSwan

**Japanese title:** FEVER SANKYO公式パチンコシミュレーション for ワンダースワン（ふぃーばー さんきょーこうしきぱちんこしみゅれーしょん ふぉー わんだーすわん） *(from one source; not confirmed by a second)*

<a href="images/fever-sankyo-koushiki-pachinko-simulation-for-wonderswan/title-menus/f000092.png"><img src="images/fever-sankyo-koushiki-pachinko-simulation-for-wonderswan/title-menus/f000092.png" width="224" alt="Fever: Sankyo Koushiki Pachinko Simulation for WonderSwan screenshot"></a>

**Fever: Sankyo Koushiki Pachinko Simulation for WonderSwan** (Japanese: FEVER SANKYO公式パチンコシミュレーション for ワンダースワン) is a WonderSwan game. **Release:** Japan: 9 December 1999. It was developed by Bec and published by Interbec. The cartridge header declares [EEPROM](Glossary#eeprom) on the cartridge (128 bytes). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `f26b0215c49e04cb8ef6f031b627dff6a49d2015`).

**What's documented here:** partial notes on its save data; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Save data](#save-data) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/fever-sankyo-koushiki-pachinko-simulation-for-wonderswan/title-menus/f000092.png"><img src="images/fever-sankyo-koushiki-pachinko-simulation-for-wonderswan/title-menus/f000092.png" width="224" alt="Fever: Sankyo Koushiki Pachinko Simulation for WonderSwan screenshot"></a> <a href="images/fever-sankyo-koushiki-pachinko-simulation-for-wonderswan/opening/f000884.png"><img src="images/fever-sankyo-koushiki-pachinko-simulation-for-wonderswan/opening/f000884.png" width="224" alt="Fever: Sankyo Koushiki Pachinko Simulation for WonderSwan screenshot"></a> <a href="images/fever-sankyo-koushiki-pachinko-simulation-for-wonderswan/title-menus/f000364.png"><img src="images/fever-sankyo-koushiki-pachinko-simulation-for-wonderswan/title-menus/f000364.png" width="224" alt="Fever: Sankyo Koushiki Pachinko Simulation for WonderSwan screenshot"></a> <a href="images/fever-sankyo-koushiki-pachinko-simulation-for-wonderswan/title-menus/f000524.png"><img src="images/fever-sankyo-koushiki-pachinko-simulation-for-wonderswan/title-menus/f000524.png" width="224" alt="Fever: Sankyo Koushiki Pachinko Simulation for WonderSwan screenshot"></a> <a href="images/fever-sankyo-koushiki-pachinko-simulation-for-wonderswan/title-menus/f002414.png"><img src="images/fever-sankyo-koushiki-pachinko-simulation-for-wonderswan/title-menus/f002414.png" width="224" alt="Fever: Sankyo Koushiki Pachinko Simulation for WonderSwan screenshot"></a> <a href="images/fever-sankyo-koushiki-pachinko-simulation-for-wonderswan/title-menus/f003314.png"><img src="images/fever-sankyo-koushiki-pachinko-simulation-for-wonderswan/title-menus/f003314.png" width="224" alt="Fever: Sankyo Koushiki Pachinko Simulation for WonderSwan screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 38 pictures: [screenshot gallery](Fever-Sankyo-Koushiki-Pachinko-Simulation-for-WonderSwan-Screenshots).

## Save data

**Detailed save map:** [Fever: Sankyo Koushiki Pachinko Simulation for WonderSwan save map](Fever-Sankyo-Koushiki-Pachinko-Simulation-for-WonderSwan-Save-map): every field, where it sits and what it means.

The game's save code uses battery-backed [SRAM](Glossary#sram) on the cartridge and an EEPROM on the cartridge.

Save blocks seen being loaded or saved (where they sit in save memory, and the [CPU address](Glossary#addresses-c0002837-0x0500-0x32078a) they are copied to):

- cartridge EEPROM 0x0-0xf (16 bytes) <-> RAM 0x57a
- cartridge EEPROM 0x10-0x1f (16 bytes) <-> RAM 0x58e
- cartridge EEPROM 0x20-0x2f (16 bytes) <-> RAM 0x58e
- cartridge EEPROM 0x30-0x3f (16 bytes) <-> RAM 0x58e

No checksum over the save blocks was found.

Save code (segment:offset): writes `f000:0454`; reads `f000:03ae`.

**What the save holds:** 19 fields are mapped, including r57a_gap057a, r58e_, ra7c_0a7c, ra7c_0a7e, ra7c_0a, ra7c_gap0a.

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Save (EEPROM): SDK save library (reads a word from the WonderSwan's built-in EEPROM (monochrome-mode version)); SDK save library (standard build) (unlocks the cartridge save EEPROM for writing (write-enable); reads a word from the save EEPROM in the cartridge; writes a word to the save EEPROM in the cartridge; writes a word to the WonderSwan's built-in EEPROM).
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; starts playback of a sampled voice clip stored in a ROM bank; initialises/resets the sound system (clears all tracks, sets hardware defaults); stops sampled voice playback); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (10)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x150802 |
| sdk_sound_update_channel_mask | 0x1507d6 |
| sdk_sound_start_banked_voice | 0x150a98 |
| sdk_sound_init | 0x15006e |
| sdk_sound_stop_voice | 0x150b15 |
| ws_eeprom_read_word_internal | 0x1f02e2 |
| ws_eeprom_write_word_internal | 0x1f030f |
| ws_eeprom_write_unlock | 0x1f0351 |
| ws_eeprom_read_word | 0x1f03ae |
| ws_eeprom_write_word | 0x1f0454 |

</details>

- **Code analysis:** work in progress; 188 functions identified so far. How much of the game's code that covers is not known yet.
- **Button state in RAM:** `0530` (held, 2 bytes), `0532` (just pressed, 2 bytes), `058e` (just pressed, 1 byte), `058f` (just pressed, 1 byte), `059c` (just pressed, 1 byte), `059d` (just pressed, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 2 MiB (16 Mbit), Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `f26b0215c49e04cb8ef6f031b627dff6a49d2015`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://gamefaqs.gamespot.com/wonderswan/576563-fever-sankyo-koushiki-pachinko-simulation-for-wonderswan/images?pid=576563&img=4) [3](https://gamefaqs.gamespot.com/wonderswan/576563-fever-sankyo-koushiki-pachinko-simulation-for-wonderswan/data).
