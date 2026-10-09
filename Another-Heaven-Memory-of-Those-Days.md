# Another Heaven: Memory of Those Days

**Japanese title:** アナザヘヴン〜memory of those days〜（あなざへゔん めもりー おぶ ぞーず でいず）

<a href="images/another-heaven-memory-of-those-days/opening/f005020.png"><img src="images/another-heaven-memory-of-those-days/opening/f005020.png" width="144" alt="Another Heaven: Memory of Those Days screenshot"></a>

**Another Heaven: Memory of Those Days** (Japanese: アナザヘヴン〜memory of those days〜) is a WonderSwan Color game. **Release:** Japan: 21 December 2000. It was developed and published by Omega Micott. It saves to [EEPROM](Glossary#eeprom) on the cartridge (2 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `caf4a8de853ded732b2a72619acf2784eeceafc7`).

**What's documented here:** its online (WonderGate) features; developer leftovers found in the code; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Hidden features and debug menus](#hidden-features-and-debug-menus) · [Online features](#online-features) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/another-heaven-memory-of-those-days/opening/f000168.png"><img src="images/another-heaven-memory-of-those-days/opening/f000168.png" width="144" alt="Another Heaven: Memory of Those Days screenshot"></a> <a href="images/another-heaven-memory-of-those-days/opening/f000454.png"><img src="images/another-heaven-memory-of-those-days/opening/f000454.png" width="144" alt="Another Heaven: Memory of Those Days screenshot"></a> <a href="images/another-heaven-memory-of-those-days/opening/f002420.png"><img src="images/another-heaven-memory-of-those-days/opening/f002420.png" width="144" alt="Another Heaven: Memory of Those Days screenshot"></a> <a href="images/another-heaven-memory-of-those-days/opening/f002876.png"><img src="images/another-heaven-memory-of-those-days/opening/f002876.png" width="144" alt="Another Heaven: Memory of Those Days screenshot"></a> <a href="images/another-heaven-memory-of-those-days/opening/f005020.png"><img src="images/another-heaven-memory-of-those-days/opening/f005020.png" width="144" alt="Another Heaven: Memory of Those Days screenshot"></a> <a href="images/another-heaven-memory-of-those-days/title-menus/f000348.png"><img src="images/another-heaven-memory-of-those-days/title-menus/f000348.png" width="144" alt="Another Heaven: Memory of Those Days screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 12 pictures: [screenshot gallery](Another-Heaven-Memory-of-Those-Days-Screenshots).

## Hidden features and debug menus

Developer leftovers found in the game code. None of them can be reached in the game yet, and there is no patch for them.

- **Save memory error screen (not a debug feature)**: A plain error screen the game shows when its save memory (EEPROM) cannot be set up, read or written. The messages are "EEPROM Init Error.", "EEPROM Read Error" and "EEPROM Write Error", with "Press Button to Continue." Found in the code; we could not trigger it in the emulator: with random or blank (all 0xFF) save memory the game boots normally and sets the save up again. The save routines appear to report an error only when the chip itself fails, so bad save data cannot bring this screen up. (found in the code; we could not trigger it in the emulator)
- **WonderGate error screen (not a debug feature)**: An error screen for the WonderGate mobile-phone adapter, headed "WONDERGATE ERROR" with an error "CODE" and "PUSH ANY KEY". (works on the unmodified game)

## Online features

Features that used the [WonderGate](Glossary#wondergate) mobile adapter. The original service is shut down; the last column says how hard it would be to make each one work again with a replacement server.

| Feature | Needs data from the server | Could it work again? |
|---|---|---|
| dial config: Phone editor + 2 modem options, EEPROM-backed, fully local | no | easily |
| score ranking | yes | with moderate work |

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Save (EEPROM): SDK save library (reads a word from the WonderSwan's built-in EEPROM (monochrome-mode version)); SDK save library (standard build) (unlocks the cartridge save EEPROM for writing (write-enable); reads a word from the save EEPROM in the cartridge; writes a word to the save EEPROM in the cartridge; writes a word to the WonderSwan's built-in EEPROM).
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; starts playback of a sampled voice clip stored in a ROM bank; initialises/resets the sound system (clears all tracks, sets hardware defaults); stops sampled voice playback); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (13)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x3e079d |
| sdk_sound_update_channel_mask | 0x3e0771 |
| sdk_sound_start_banked_voice | 0x3e0a33 |
| sdk_sound_init | 0x3e0022 |
| sdk_sound_stop_voice | 0x3e0ab0 |
| ws_eeprom_read_word_internal | 0x3402ea |
| ws_eeprom_write_word_internal | 0x340317 |
| ws_eeprom_write_unlock | 0x340359 |
| ws_eeprom_read_word | 0x3403b6 |
| ws_eeprom_write_word | 0x34045c |
| sdk_ieep_registry_find | 0x34016e |
| sdk_ieep_registry_pick_slot | 0x340230 |
| sdk_ieep_registry_update_rank | 0x340199 |

</details>

- **Code analysis:** our Ghidra analysis of this ROM currently identifies 362 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `0262` (held, 2 bytes); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 4 MB (32 Mbit), Bandai 2001 mapper; SHA-1 `caf4a8de853ded732b2a72619acf2784eeceafc7`.
- **Sources** for the release date and developer: [1](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [2](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [3](https://gamefaqs.gamespot.com/company/73177-omega-micott) [4](https://gamefaqs.gamespot.com/wsc/579974-another-heaven-memory-of-those-days/data) [5](https://www.gamesdatabase.org/game/bandai-wonderswan-color/another-heaven-memory-of-those-days).

<details><summary>Text found in the ROM (7 strings: debug messages 4, library 3)</summary>

| ROM offset | Text |
|---|---|
| 0x346d53 | http://heaven.wgg.channel.or.jp/swan-ranking |
| 0x346d84 | Content-Type: application/x-www-form-urlencoded |
| 0x349d43 | EEPROM Init Error.\|Press Button to Continue. |
| 0x34a109 | EEPROM Read Error |
| 0x34a144 | EEPROM Write Error |
| 0x353810 | WONDERGATE ERROR |
| 0x3f7fea | User-Agent: SWAN/1.0 |

</details>
