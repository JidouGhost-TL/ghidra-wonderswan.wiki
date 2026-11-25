# Trump Collection: Bottom-Up Teki Trump Seikatsu

**Japanese title:** トランプコレクション ボトムアップ的トランプ生活（とらんぷこれくしょん ぼとむあっぷてき とらんぷせいかつ）

<a href="images/trump-collection-bottom-up-teki-trump-seikatsu/title-menus/f000902.png"><img src="images/trump-collection-bottom-up-teki-trump-seikatsu/title-menus/f000902.png" width="224" alt="Trump Collection: Bottom-Up Teki Trump Seikatsu screenshot"></a>

**Trump Collection: Bottom-Up Teki Trump Seikatsu** (Japanese: トランプコレクション ボトムアップ的トランプ生活) is a WonderSwan game. **Release:** Japan: 1 July 1999. It was probably developed and published by Bottom Up. The cartridge header declares no save memory. This page documents one cartridge version. **Version:** Japan, revision 1 ([retail ROM](Glossary#retail-rom) SHA-1 `9313e6d7090e91cca0304dc450b2f2f87329ae7a`).

**What's documented here:** partial notes on its save data; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Save data](#save-data) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/trump-collection-bottom-up-teki-trump-seikatsu/opening/f000190.png"><img src="images/trump-collection-bottom-up-teki-trump-seikatsu/opening/f000190.png" width="224" alt="Trump Collection: Bottom-Up Teki Trump Seikatsu screenshot"></a> <a href="images/trump-collection-bottom-up-teki-trump-seikatsu/opening/f000860.png"><img src="images/trump-collection-bottom-up-teki-trump-seikatsu/opening/f000860.png" width="224" alt="Trump Collection: Bottom-Up Teki Trump Seikatsu screenshot"></a> <a href="images/trump-collection-bottom-up-teki-trump-seikatsu/title-menus/f000442.png"><img src="images/trump-collection-bottom-up-teki-trump-seikatsu/title-menus/f000442.png" width="224" alt="Trump Collection: Bottom-Up Teki Trump Seikatsu screenshot"></a> <a href="images/trump-collection-bottom-up-teki-trump-seikatsu/title-menus/f000622.png"><img src="images/trump-collection-bottom-up-teki-trump-seikatsu/title-menus/f000622.png" width="224" alt="Trump Collection: Bottom-Up Teki Trump Seikatsu screenshot"></a> <a href="images/trump-collection-bottom-up-teki-trump-seikatsu/title-menus/f000694.png"><img src="images/trump-collection-bottom-up-teki-trump-seikatsu/title-menus/f000694.png" width="224" alt="Trump Collection: Bottom-Up Teki Trump Seikatsu screenshot"></a> <a href="images/trump-collection-bottom-up-teki-trump-seikatsu/title-menus/f000902.png"><img src="images/trump-collection-bottom-up-teki-trump-seikatsu/title-menus/f000902.png" width="224" alt="Trump Collection: Bottom-Up Teki Trump Seikatsu screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 24 pictures: [screenshot gallery](Trump-Collection-Bottom-Up-Teki-Trump-Seikatsu-Screenshots).

## Save data

**Detailed save map:** [Trump Collection: Bottom-Up Teki Trump Seikatsu save map](Trump-Collection-Bottom-Up-Teki-Trump-Seikatsu-Save-map): every field, where it sits and what it means.

The game's save code uses battery-backed [SRAM](Glossary#sram) on the cartridge, an [EEPROM](Glossary#eeprom) on the cartridge, the console's built-in EEPROM.

Save blocks seen being loaded or saved (where they sit in save memory, and the [CPU address](Glossary#addresses-c0002837-0x0500-0x32078a) they are copied to):

- built-in EEPROM 0xe-0x17 (10 bytes) <-> RAM 0xc2
- built-in EEPROM 0x60-0x6f (16 bytes) <-> RAM 0x8b

No checksum over the save blocks was found.

Save code (segment:offset): writes `8000:5c8f`; reads `8000:59c7`, `8000:5a0a`, `8000:5c62`.

**What the save holds:** 8 fields are mapped, including owner_gap008b(contains var_0098,var_0099,var_009a), ieep_00c, ieep_gap00ca.

## Sound

**Swankit sound CLI (Swankit v0.1.2+ / source build):**

```sh
swankit sound sdk-discover --rom "<rom>" --out-json "link.json" --json
swankit sound sdk-render --rom "<rom>" --auto-link --song 1 --ticks 2400 --out-json "meta.json" --out-wav "song.wav" --out-events "events.tsv"
```

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Save (EEPROM): SDK save library (reads a word from the WonderSwan's built-in EEPROM (monochrome-mode version)); SDK save library (standard build) (unlocks the cartridge save EEPROM for writing (write-enable); reads a word from the save EEPROM in the cartridge; writes a word to the save EEPROM in the cartridge; writes a word to the WonderSwan's built-in EEPROM).
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; starts playback of a sampled voice clip stored in a ROM bank; initialises/resets the sound system (clears all tracks, sets hardware defaults); stops sampled voice playback); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (13)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x0c079d |
| sdk_sound_update_channel_mask | 0x0c0771 |
| sdk_sound_start_banked_voice | 0x0c0a33 |
| sdk_sound_init | 0x0c0022 |
| sdk_sound_stop_voice | 0x0c0ab0 |
| ws_eeprom_read_word_internal | 0x085c62 |
| ws_eeprom_write_word_internal | 0x085c8f |
| ws_eeprom_write_unlock | 0x085cd1 |
| ws_eeprom_read_word | 0x085d2e |
| ws_eeprom_write_word | 0x085dd4 |
| sdk_ieep_registry_find | 0x085ae6 |
| sdk_ieep_registry_pick_slot | 0x085ba8 |
| sdk_ieep_registry_update_rank | 0x085b11 |

</details>

- **Code analysis:** work in progress; 439 functions identified so far. How much of the game's code that covers is not known yet.
- **Button state in RAM:** `00a2` (held, 2 bytes), `00a4` (just pressed, 2 bytes), `00a6` (auto-repeat, 2 bytes), `00b2` (previous frame, 2 bytes), `1803` (previous frame, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 1 MiB (8 Mbit); footer declares 4 Mbit, which differs from the file size, Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `9313e6d7090e91cca0304dc450b2f2f87329ae7a`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games).
