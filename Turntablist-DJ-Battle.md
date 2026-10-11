# Turntablist: DJ Battle

**Japanese title:** TURNTABLIST －DJバトル－（たーんてーぶりすと でぃーじぇー ばとる）

<a href="images/turntablist-dj-battle/title-menus/f001060.png"><img src="images/turntablist-dj-battle/title-menus/f001060.png" width="224" alt="Turntablist: DJ Battle screenshot"></a>

**Turntablist: DJ Battle** (Japanese: TURNTABLIST －DJバトル－) is a WonderSwan game. **Release:** Japan: 25 November 1999. It was probably developed by Bandai. The cartridge header declares [EEPROM](Glossary#eeprom) on the cartridge (2 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `858f1f57b5522a1701cc8a0abae43cec948e26a6`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/turntablist-dj-battle/opening/f000418.png"><img src="images/turntablist-dj-battle/opening/f000418.png" width="224" alt="Turntablist: DJ Battle screenshot"></a> <a href="images/turntablist-dj-battle/opening/f000548.png"><img src="images/turntablist-dj-battle/opening/f000548.png" width="224" alt="Turntablist: DJ Battle screenshot"></a> <a href="images/turntablist-dj-battle/opening/f001160.png"><img src="images/turntablist-dj-battle/opening/f001160.png" width="224" alt="Turntablist: DJ Battle screenshot"></a> <a href="images/turntablist-dj-battle/opening/f001530.png"><img src="images/turntablist-dj-battle/opening/f001530.png" width="224" alt="Turntablist: DJ Battle screenshot"></a> <a href="images/turntablist-dj-battle/opening/f001880.png"><img src="images/turntablist-dj-battle/opening/f001880.png" width="224" alt="Turntablist: DJ Battle screenshot"></a> <a href="images/turntablist-dj-battle/opening/f002230.png"><img src="images/turntablist-dj-battle/opening/f002230.png" width="224" alt="Turntablist: DJ Battle screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 42 pictures: [screenshot gallery](Turntablist-DJ-Battle-Screenshots).

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. The emulators took different code paths in this sample. Possible cause of the difference: interrupt timing. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Save (EEPROM): SDK save library (reads a word from the WonderSwan's built-in EEPROM (monochrome-mode version)); SDK save library (standard build) (unlocks the cartridge save EEPROM for writing (write-enable); reads a word from the save EEPROM in the cartridge; writes a word to the save EEPROM in the cartridge; writes a word to the WonderSwan's built-in EEPROM).

<details><summary>Library routines found in this ROM (8)</summary>

| Routine | ROM offset |
|---|---|
| ws_eeprom_read_word_internal | 0x3f02e2 |
| ws_eeprom_write_word_internal | 0x3f030f |
| ws_eeprom_read_word | 0x3f03ad |
| ws_eeprom_write_word | 0x3f0453 |
| ws_eeprom_write_unlock | 0x3f0351 |
| sdk_ieep_registry_find | 0x3f0166 |
| sdk_ieep_registry_pick_slot | 0x3f0228 |
| sdk_ieep_registry_update_rank | 0x3f0191 |

</details>

- **Code analysis:** work in progress; 391 functions identified so far. How much of the game's code that covers is not known yet.
- **Button state in RAM:** `045a` (just pressed, 2 bytes), `045c` (held, 2 bytes), `045e` (auto-repeat, 2 bytes); bit values (hex): 10=Y1, 20=Y2, 40=Y3, 80=Y4, 100=X1, 200=X2, 400=X3, 800=X4, 2000=START, 4000=A, 8000=B.
- **ROM:** 4 MiB (32 Mbit), Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `858f1f57b5522a1701cc8a0abae43cec948e26a6`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/%E3%83%AF%E3%83%B3%E3%83%80%E3%83%BC%E3%82%B9%E3%83%AF%E3%83%B3%E3%81%AE%E3%82%B2%E3%83%BC%E3%83%A0%E3%82%BF%E3%82%A4%E3%83%88%E3%83%AB%E4%B8%80%E8%A6%A7) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games).
