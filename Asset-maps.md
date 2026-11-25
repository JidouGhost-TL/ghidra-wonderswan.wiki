# Asset maps

An asset map identifies locations and formats of selected pictures, screen layouts, palettes, fonts, text or sampled sounds in one cartridge version. It gives the byte ranges, encoding, and which other places in the ROM point at them when those references are known. It contains location and format metadata. Use the map with your own copy of the matching cartridge image.

Follow the game link below to download its JSON map. [Swankit](Swankit-Assets) verifies the cartridge image and extracts the listed items. Some maps include the information needed to preview a complete screen or edit an item. Games with a tested example patch show it beside the map.

For recognition clues and confirmation methods, see [Common data formats](Common-Data-Formats).

## Games with a map

| Game | Japanese title | Verified use |
|---|---|---|
| [Battle Spirit: Digimon Frontier](Battle-Spirit-Digimon-Frontier#graphics-and-text) | バトルスピリット デジモンフロンティア | Extraction |
| [Cardcaptor Sakura: Sakura to Fushigi na Clow Card](Cardcaptor-Sakura-Sakura-to-Fushigi-na-Clow-Card#graphics-and-text) | カードキャプターさくら 〜さくらとふしぎなクロウカード〜 | Extraction and editing examples (image swap, text edit in place) |
| [Digimon Adventure 02: D1 Tamers](Digimon-Adventure-02-D1-Tamers#graphics-and-text) | デジモンアドベンチャー02 ディーワンテイマーズ | Extraction |
| [Digimon Anode/Cathode Tamer: Veedramon Version](Digimon-Anode-Cathode-Tamer-Veedramon-Version#graphics-and-text) | – | Extraction |
| [Final Lap Special](Final-Lap-Special#graphics-and-text) | ファイナルラップスペシャル | Extraction |
| [Hunter × Hunter: Greed Island](Hunter-x-Hunter-Greed-Island#graphics-and-text) | HUNTER×HUNTER G・I | Extraction |
| [Hunter × Hunter: Ishi o Tsugu Mono](Hunter-x-Hunter-Ishi-o-Tsugu-Mono#graphics-and-text) | HUNTER×HUNTER 〜意志を継ぐ者〜 | Extraction |
| [Hunter × Hunter: Michibikareshi Mono](Hunter-x-Hunter-Michibikareshi-Mono#graphics-and-text) | HUNTER×HUNTER 〜導かれし者〜 | Extraction |
| [Hunter × Hunter: Sorezore no Ketsui](Hunter-x-Hunter-Sorezore-no-Ketsui#graphics-and-text) | HUNTER×HUNTER 〜それぞれの決意〜 | Extraction |
| [Inuyasha: Kagome no Sengoku Nikki](Inuyasha-Kagome-no-Sengoku-Nikki#graphics-and-text) | 犬夜叉 〜かごめの戦国日記〜 | Extraction |
| [Inuyasha: Kagome no Yume Nikki](Inuyasha-Kagome-no-Yume-Nikki#graphics-and-text) | 犬夜叉 〜かごめの夢日記〜 | Extraction |
| [Kidou Senshi Gundam Vol. 3: A Baoa Qu](Kidou-Senshi-Gundam-Vol-3-A-Baoa-Qu#graphics-and-text) | 機動戦士ガンダムVol.3 A BAOA QU | Extraction and editing examples (image swap) |
| [Last Alive](Last-Alive#graphics-and-text) | LAST ALIVE | Extraction |
| [Macross: True Love Song](Macross-True-Love-Song#graphics-and-text) | 超時空要塞マクロス 〜トゥルー・ラブソング〜 | Extraction |
| [Meitantei Conan: Majutsushi no Chousenjou!](Meitantei-Conan-Majutsushi-no-Chousenjou#graphics-and-text) | 名探偵コナン 魔術師の挑戦状! | Extraction |
| [Meitantei Conan: Yuugure no Oujo](Meitantei-Conan-Yuugure-no-Oujo#graphics-and-text) | 名探偵コナン 夕暮れの皇女 | Extraction |
| [One Piece: Treasure Wars 2: Buggy Land e Youkoso](One-Piece-Treasure-Wars-2-Buggy-Land-e-Youkoso#graphics-and-sampled-sound) | From TV animation ONE PIECE トレジャーウォーズ2 バギーランドへようこそ | Extraction |
| [Pocket no Naka no Doraemon](Pocket-no-Naka-no-Doraemon#graphics-and-text) | ポケットの中のDoraemon | Extraction |
| [Romancing SaGa](Romancing-SaGa#graphics-and-text) | ロマンシング サ・ガ | Extraction and editing examples (image swap) |
| [SD Gundam Eiyuuden: Kishi Densetsu](SD-Gundam-Eiyuuden-Kishi-Densetsu#graphics-and-text) | SDガンダム英雄伝 騎士伝説 | Extraction |
| [Shaman King: Asu e no Ishi](Shaman-King-Asu-e-no-Ishi#graphics-and-text) | シャーマンキング 未来への意志 | Extraction |
| [Tonpuusou](Tonpuusou#graphics-and-text) | 東風荘 | Extraction |
| [X: Card of Fate](X-Card-of-Fate#sampled-sound) | X CARD OF FATE | Extraction |
| [XI [sai] Little](XI-sai-Little#sampled-sound) | Xi［sai］Little | Extraction |

Maps grow as more of each game is understood. Some maps cover a large part of a game's graphics and text and were built from the game code that loads each item; others cover only the title screen and were found automatically, by matching what the emulator showed against the bytes in the ROM. Each game page says which.

## Is the map for my copy?

A map belongs to exactly one ROM. Its `rom` entry gives the ROM's SHA-256 and size; the game page gives the CRC32 too. Check your file against them first (see [How to apply a patch](How-to-apply-a-patch)). Another revision or a modified file has its data in other places, and the map will not fit it.

## What is in the file

Numbers are written as hexadecimal strings such as `"0x1f04e0"`; offsets count bytes from the start of the ROM file ([Glossary](Glossary#addresses-c0002837-0x0500-0x32078a)).

| Field | What it holds |
|---|---|
| `schema` | The format name and version (version 1). |
| `rom` | `sha256` and `size` of the one ROM the map describes, and a `label` with the game's name. |
| `charmaps` | The character codes the game's text uses, by name (how bytes become characters). |
| `free_space` | Unused areas of the ROM (`offset`, `length`, the `fill` byte found there): the only places an item that grows may be moved to. |
| `assets` | The items, one per line (below). |
| `screens` | Whole screens put together from several tilemaps (`layers` at pixel positions over a `back_color`), such as the title screen. |
| `coverage` | A short note on what the map covers and what it does not. |

### Items

Each item has an `id` (a short name, unique in the map) and a `kind`: `tiles`, `tilemap`, `palette`, `font`, `text`, `pointer-table`, `music`, `sound-effect`, `pcm` (sampled sound), `data-table` or `other`.

| Field | What it holds |
|---|---|
| `offset`, `length` | Where the bytes start in the ROM and how many there are. Text that ends with an end code may leave out the length. |
| `codec` | How the bytes are packed: `raw` (as they are) or one of the compression schemes some games use (`ws-lz-rle-7f`, `ws-lz-bits-16`, `ws-okumura-lzss`). |
| `address` | Where the CPU sees the item (bank or segment), for reading the game code. |
| `format` | How to decode the item; depends on the kind (below). |
| `relations` | Which other items it needs: the tiles and palettes a tilemap is drawn with, the character code and font a text uses. |
| `references` | Every known place in the ROM that points at the item (below). `references_complete` says the list is complete. |
| `overlaps` | Other items that share some of the same bytes (for example two strings that end the same way). |
| `confidence`, `evidence` | `high` when the item was found through the game code that loads it, `medium` when it was found by matching what the emulator showed. |

### Formats by kind

- **tiles:** `bpp` 2 or 4 bits per pixel, `layout` `planar` or `packed` (see [Tile and bpp](Glossary#tile-and-bpp)).
- **tilemap:** `width` and `height` in tiles and the cell format `entry`: `ws-word` (the console's own 16-bit screen cell: tile number, palette, tile bank and flips), `byte` (one byte per cell plus a base tile number) or `index12-flip` (a game's own 12-bit tile index with flips). The tiles relation says where in video memory each tile set is loaded.
- **palette:** `rgb444` (colour models: 16 colours of 4 bits per red, green and blue) or `mono-lut` (the original WonderSwan: four shade numbers per palette, with `shades` giving the console's eight grey levels).
- **font:** bits per pixel, the size of one character in tiles (`tiles_wide`, `tiles_high`), the number of characters (`count`) and the bytes per character (`stride`).
- **text:** the character code in `relations`; `pad` is the byte that fills the unused end of a fixed-size slot.
- **pointer-table:** how each entry is stored and which items the entries point at.
- **pcm:** the sample rate (unsigned 8-bit samples).

A font entry from the Cardcaptor Sakura map, as an example:

```
{"id": "font.main-wide", "kind": "font", "offset": "0x1f04e0", "length": "0x1a40",
 "format": {"bpp": 1, "tiles_wide": 2, "tiles_high": 2, "count": "0xd2", "stride": "0x20", "width": "0x10"},
 "confidence": "high", "evidence": {"loader": "located through the game code that loads it"}}
```

210 characters of 16 × 16 pixels (2 × 2 tiles), one bit per pixel, 32 bytes each, starting at ROM offset 0x1F04E0.

### Pointers

Games find their data through pointers stored elsewhere in the ROM: in tables, or as numbers inside the program code. Each entry in `references` says where such a pointer is (`at`), how many bytes it has (`width`) and how it is formed. A plain pointer stores the item's offset, optionally plus `add` and shifted right by `shift` (a bank number is the offset shifted right by 16). A `far` pointer stores a 16-bit offset and a 16-bit segment, the way the console's CPU addresses memory; `window` and `segment_base` say which part of the ROM the segment shows. Knowing every pointer is what allows an item to move.

## Changing an item

An edited picture or line is encoded the same way as the original. If it fits in the original space it is written in place, and nothing else in the ROM changes. If it is larger, it can only move into a free area, and only when the map lists every pointer to it and each pointer can reach the new place (a pointer cannot leave its bank); the pointers are then rewritten. Otherwise nothing is written. The cartridge checksum at the end of the ROM is always updated. A picture shared by several places on screen must stay the same in all of them.

Maps are built only from data stored in the ROM, never from screenshots; screenshots on the game pages show the result.
