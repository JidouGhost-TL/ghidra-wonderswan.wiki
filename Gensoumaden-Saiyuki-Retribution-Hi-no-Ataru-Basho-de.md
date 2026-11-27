# Gensoumaden Saiyuki Retribution: Hi no Ataru Basho de

**Japanese title:** 幻想魔伝最遊記 Retribution 〜陽のあたる場所で〜（げんそうまでんさいゆうき りとりびゅーしょん ひのあたるばしょで）

<a href="images/gensoumaden-saiyuki-retribution-hi-no-ataru-basho-de/title-menus/f000312.png"><img src="images/gensoumaden-saiyuki-retribution-hi-no-ataru-basho-de/title-menus/f000312.png" width="224" alt="Gensoumaden Saiyuki Retribution: Hi no Ataru Basho de screenshot"></a>

**Gensoumaden Saiyuki Retribution: Hi no Ataru Basho de** (Japanese: 幻想魔伝最遊記 Retribution 〜陽のあたる場所で〜) is a WonderSwan Color game. **Release:** Japan: 7 June 2001. It was probably developed by PicPac-Airreal and published by Soeishinsha. The cartridge header declares [EEPROM](Glossary#eeprom) on the cartridge (2 KB). This page documents one cartridge version. **Version:** Japan, revision 2 ([retail ROM](Glossary#retail-rom) SHA-1 `adbe6e38a0bc6a2d19da64a444071977b771f14f`).

**What's documented here:** where selected resources are stored, with a map for extracting them; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Graphics and text](#graphics-and-text) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/gensoumaden-saiyuki-retribution-hi-no-ataru-basho-de/opening/f000034.png"><img src="images/gensoumaden-saiyuki-retribution-hi-no-ataru-basho-de/opening/f000034.png" width="224" alt="Gensoumaden Saiyuki Retribution: Hi no Ataru Basho de screenshot"></a> <a href="images/gensoumaden-saiyuki-retribution-hi-no-ataru-basho-de/title-menus/f000312.png"><img src="images/gensoumaden-saiyuki-retribution-hi-no-ataru-basho-de/title-menus/f000312.png" width="224" alt="Gensoumaden Saiyuki Retribution: Hi no Ataru Basho de screenshot"></a> <a href="images/gensoumaden-saiyuki-retribution-hi-no-ataru-basho-de/opening/f000922.png"><img src="images/gensoumaden-saiyuki-retribution-hi-no-ataru-basho-de/opening/f000922.png" width="224" alt="Gensoumaden Saiyuki Retribution: Hi no Ataru Basho de screenshot"></a> <a href="images/gensoumaden-saiyuki-retribution-hi-no-ataru-basho-de/opening/f001300.png"><img src="images/gensoumaden-saiyuki-retribution-hi-no-ataru-basho-de/opening/f001300.png" width="224" alt="Gensoumaden Saiyuki Retribution: Hi no Ataru Basho de screenshot"></a> <a href="images/gensoumaden-saiyuki-retribution-hi-no-ataru-basho-de/opening/f001602.png"><img src="images/gensoumaden-saiyuki-retribution-hi-no-ataru-basho-de/opening/f001602.png" width="224" alt="Gensoumaden Saiyuki Retribution: Hi no Ataru Basho de screenshot"></a> <a href="images/gensoumaden-saiyuki-retribution-hi-no-ataru-basho-de/opening/f001814.png"><img src="images/gensoumaden-saiyuki-retribution-hi-no-ataru-basho-de/opening/f001814.png" width="224" alt="Gensoumaden Saiyuki Retribution: Hi no Ataru Basho de screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 55 pictures: [screenshot gallery](Gensoumaden-Saiyuki-Retribution-Hi-no-Ataru-Basho-de-Screenshots).

## Graphics and text

This game's [asset map](Asset-maps) gives the locations, sizes and formats of selected resources in the ROM. Use it with your own copy of the cartridge image.
This download has been checked for extraction. Screen composition and editing are separate workflows.

**What the map covers:** Verified map with 31 non-overlapping entries (7 tile sets, 1 tilemap, 4 palettes, 4 data tables and 15 raw data ranges), stored uncompressed, spanning 91,794 ROM bytes. Includes 1 screen composition. Use `swankit assets verify` and `swankit assets extract` with your own matching ROM to validate and unpack the listed entries.

| What | Entries |
|---|---|
| Tile sets | 7 |
| Tilemaps (screen layouts) | 1 |
| Palettes | 4 |
| Data tables | 4 |
| Other | 15 |

Together the entries span 91,794 of the ROM's 2,097,152 bytes.

**Download the map:** [asset map (JSON, 22,320 bytes)](https://raw.githubusercontent.com/wiki/JidouGhost-TL/ghidra-wonderswan/formats/gensoumaden-saiyuki-retribution-hi-no-ataru-basho-de/asset-map.json), for the retail ROM with [CRC32](Glossary#crc32-and-sha-256) `446e2581`, SHA-256 `1fc68fb1478b9e552fd01ce9a38499afa05751998186bc7b6a7d5cce915c03a3`. See [working with assets in Swankit](Swankit-Assets) to verify the map and extract its entries.

Commands below use `formatkit.asset-map.v1` (**Swankit v0.1.2+ / source build**; see [Getting started](Swankit-Getting-Started#building-from-source-v012--source-build)):

```sh
swankit map verify "<rom>" "asset-map.json" --json
swankit assets export "<rom>" --asset-map "asset-map.json" -o "out-dir"
```

**Limits:** The map covers the listed verified entries for extraction only; fonts, readable game text and in-place editing are outside this extraction scope.

## Sound

**Swankit sound CLI (Swankit v0.1.2+ / source build):**

```sh
swankit sound sdk-discover --rom "<rom>" --out-json "link.json" --json
swankit sound sdk-render --rom "<rom>" --auto-link --song 1 --ticks 2400 --out-json "meta.json" --out-wav "song.wav" --out-events "events.tsv"
```

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## ROM Map & Coverage

Byte-level ROM partition combining static disassembly, runtime execution traces, and the verified asset map (32 x 64 KiB banks; each horizontal row is one 64 KiB bank).

![ROM Map](images/gensoumaden-saiyuki-retribution-hi-no-ataru-basho-de/rom-map.png)

| Layer | Bytes / KiB | % of ROM |
|---|---|---|
| Static code | 74.7 KiB (76,539 B) | 3.65% |
| Runtime-only code | 1.7 KiB (1,783 B) | 0.09% |
| Decoded assets | 85.8 KiB (87,904 B) | 4.19% |
| Mapped raw assets | 3.8 KiB (3,890 B) | 0.19% |
| Free space / padding | 390.9 KiB (400,274 B) | 19.09% |
| Unmapped ("Dark Matter") | 1,491.0 KiB (1,526,762 B) | 72.80% |
| **Accounted total** | **557.0 KiB (570,390 B)** | **27.20%** |

Largest unmapped block: `0x1c0000` (62.5 KiB, structured table); dominant unmapped heuristic: tile graphics; free space: 390.9 KiB.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; starts playback of a sampled voice clip stored in a ROM bank; initialises/resets the sound system (clears all tracks, sets hardware defaults); stops sampled voice playback); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (5)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x16079f |
| sdk_sound_update_channel_mask | 0x160773 |
| sdk_sound_start_banked_voice | 0x160a35 |
| sdk_sound_init | 0x160022 |
| sdk_sound_stop_voice | 0x160ab2 |

</details>

- **Code analysis:** work in progress; 652 functions identified so far. How much of the game's code that covers is not known yet.
- **Button state in RAM:** `c012` (held, 2 bytes), `c014` (just pressed, 2 bytes), `c018` (just pressed, 1 byte), `c019` (just pressed, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 2 MiB (16 Mbit), Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `adbe6e38a0bc6a2d19da64a444071977b771f14f`.
- **Sources** for the release date and developer: [1](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [2](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [3](https://gamefaqs.gamespot.com/wsc/581513-gensou-maden-saiyuuki-retribution-hi-no-ataru-basho-de).
