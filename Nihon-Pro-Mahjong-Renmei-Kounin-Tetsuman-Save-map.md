# Nihon Pro Mahjong Renmei Kounin: Tetsuman: save map

Part of [Nihon Pro Mahjong Renmei Kounin: Tetsuman](Nihon-Pro-Mahjong-Renmei-Kounin-Tetsuman#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (68 fields, 14 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0x0000 | 0x10 | unused head | Not used by the game; stays zero | - | confirmed |
| cartridge SRAM | 0x0010 | 0x1D4 | record copy A | Save record, copy A. Two copies (A at 0x0010, B at 0x01E4) are written in turn; the index at 0x0410 says which is newest. Rows below give the layout using copy A offsets; copy B has the same layout at 0x01E4 + (offset - 0x0010) | struct | confirmed |
| cartridge SRAM | 0x01E4 | 0x1D4 | record copy B | Save record, copy B (same layout as copy A) | struct | confirmed |
| cartridge SRAM | 0x03B8 | 0x58 | unused gap | Not used by the save; stays zero | - | confirmed |
| cartridge SRAM | 0x0410 | 0x6 | newest copy index | Which record copy is newest, stored three times (0x0410, 0x0412, 0x0414) for safety: 2 = copy A, 1 = copy B, 0 = no save. At power-on, if the first two disagree and the last two agree, the last two win | u16le x3 | confirmed |
| cartridge SRAM | 0x0416 | 0x4 | play counter | Running counter bumped every frame plus a random seed taken from the hardware at the title screen; kept in battery memory between sessions but not part of the save record | u16le x2 | likely |
| cartridge SRAM | 0x041A | 0x1A7A | work memory 1 | Game working memory (the game keeps its main data area in the battery memory). Not save data: rewritten from the first frames of every session | - | likely |
| cartridge SRAM | 0x1E94 | 0x1D4 | working record | Live copy of the save record that the game edits during play; it is copied into copy A or B on every save. At power-on its 16-bit sum is checked: if it does not add up to zero, both copies are treated as absent and a new game starts; otherwise the newest copy is loaded over it | struct | confirmed |
| cartridge SRAM | 0x2068 | 0x5F98 | work memory 2 | Game working memory (name-entry table, move log, screen buffers). Not save data | - | likely |
| cartridge SRAM | 0x0010 | 0x8 | player name | Player name, up to 8 characters, in the game's own one-byte character codes (for example あ = 0x90, ほ = 0x08, 0x01 = space, 0x65 = long-vowel mark); unused characters are 0 | game char codes | confirmed |
| cartridge SRAM | 0x0018 | 0x1 | player gender | Player gender chosen after name entry: 0 = male (男性), 1 = female (女性); also picks the player portrait | u8 | confirmed |
| cartridge SRAM | 0x0019 | 0x1 | menu flags | Bit flags set from the main menu in the master-match flow (exact meaning not identified) | bitflags | guessed |
| cartridge SRAM | 0x001A | 0x1 | opt bgm | Settings menu (環境設定) BGM: 1 = on (有り), 0 = off (無し) | u8 | confirmed |
| cartridge SRAM | 0x001B | 0x1 | opt alarm | Settings menu アラーム: cycles 0 -> 3 -> 1 -> 0; 3 = 自動 (shown with 3) | u8 | likely |
| cartridge SRAM | 0x001C | 0x1 | opt tsumo | Settings menu 自摸 (declaring a self-drawn win): 1 = 自動 (automatic), 0 = manual | u8 | likely |
| cartridge SRAM | 0x001D | 0x1 | opt after riichi | Settings menu 立直後 (discarding after riichi): 0 = 手動 (manual), 1 = 自動 (automatic) | u8 | confirmed |
| cartridge SRAM | 0x001E | 0x1 | opt warning | Settings menu 警告: cycles 0 -> 3 -> 1 -> 0; 3 = 自動 (shown with 3) | u8 | likely |
| cartridge SRAM | 0x001F | 0x1 | opt key layout | Settings menu キー設定: button layout choice 0-3 | u8 | likely |
| cartridge SRAM | 0x0020 | 0x1 | rule 00 | Rule setting 喰い断么 (open tanyao) (rules screen, left column, line 1): 1 = allowed (有り), 0 = not allowed | u8 | likely |
| cartridge SRAM | 0x0021 | 0x1 | rule 01 | Rule setting 裏ドラ (ura dora) (rules screen, left column, line 2): 1 = on, 0 = off | u8 | likely |
| cartridge SRAM | 0x0022 | 0x1 | rule 02 | Rule setting 槓ドラ (kan dora) (rules screen, left column, line 3): 1 = on, 0 = off | u8 | likely |
| cartridge SRAM | 0x0023 | 0x1 | rule 03 | Rule setting 槓ウラ (kan ura dora) (rules screen, left column, line 4): 1 = on, 0 = off (shown 無し with 0) | u8 | likely |
| cartridge SRAM | 0x0024 | 0x1 | rule 04 | Rule setting 二家和 (double ron) (rules screen, left column, line 5): 1 = allowed, 0 = not allowed | u8 | likely |
| cartridge SRAM | 0x0025 | 0x1 | rule 05 | Rule setting 一発 (ippatsu) (rules screen, left column, line 6): 1 = on, 0 = off | u8 | likely |
| cartridge SRAM | 0x0026 | 0x1 | rule 06 | Rule setting 一発失効 (when ippatsu is lost) (rules screen, left column, line 7): 1 = 捨前 (shown with 1); other value = the other choice | u8 | likely |
| cartridge SRAM | 0x0027 | 0x1 | rule 07 | Rule setting 二飜縛り (two-han minimum) (rules screen, left column, line 8): 1 = on, 0 = off | u8 | likely |
| cartridge SRAM | 0x0028 | 0x1 | rule 08 | Rule setting 不聴罰符 (no-ten penalty) (rules screen, right column, line 1): 1 = on, 0 = off | u8 | likely |
| cartridge SRAM | 0x0029 | 0x1 | rule 09 | Rule setting 自摸平和 (tsumo pinfu) (rules screen, right column, line 2): 1 = allowed, 0 = not allowed | u8 | likely |
| cartridge SRAM | 0x002A | 0x1 | rule 10 | Rule setting 七対子 (seven pairs fu) (rules screen, right column, line 3): 0 = 25 fu (shown with 0); 1 = the other choice | u8 | likely |
| cartridge SRAM | 0x002B | 0x1 | rule 11 | Rule setting 副露平和 (open pinfu fu) (rules screen, right column, line 4): 1 = 30 fu (shown with 1); 0 = the other choice | u8 | likely |
| cartridge SRAM | 0x002C | 0x1 | rule 12 | Rule setting 二盃口 (ryanpeikou han) (rules screen, right column, line 5): 1 = 3 han (shown with 1); 0 = the other choice | u8 | likely |
| cartridge SRAM | 0x002D | 0x1 | rule 13 | Rule setting 三四連刻 (3/4 consecutive triplets yaku) (rules screen, right column, line 6): 0 = off (shown 無し with 0), 1 = on | u8 | likely |
| cartridge SRAM | 0x002E | 0x1 | rule 14 | Rule setting 馬 (placement bonus) (rules screen, right column, line 7): 1 = 5-10 (shown with 1); other values = other choices | u8 | likely |
| cartridge SRAM | 0x002F | 0x1 | rule 15 | Rule setting 持点 (starting points) (rules screen, right column, line 8): 0 = 25,000 (shown with 0); other values = other choices | u8 | likely |
| cartridge SRAM | 0x0030 | 0x1C | suspend table | Master-match table state kept so an unfinished game can be resumed: round and hand counters, and the four players' points in units of 100 (25,000 = 250) from offset +0x14. Saved only in master-match mode | u16le x14 | likely |
| cartridge SRAM | 0x004C | 0x4A | suspend context | Master-match progress block kept for resuming: first byte is the progress state (0 = none, 1 = run started, 4 = game under way); the rest is the run context | struct | likely |
| cartridge SRAM | 0x0096 | 0x100 | suspend hand | Snapshot of the hand in progress for master-match resume: 4 bytes of hand setup, the 136-tile wall order, one packed byte, then 115 packed bytes of the move log | bytes | likely |
| cartridge SRAM | 0x0196 | 0x4 | mm opponents | Current master-match table: the opponent picked for each seat | u8 x4 | likely |
| cartridge SRAM | 0x019A | 0x1 | mm tickets at start | Ticket count copied when a master-match run is entered | u8 | likely |
| cartridge SRAM | 0x019B | 0x1 | tickets | Tickets (チケット) shown on the main menu, 0-99 | u8 | confirmed |
| cartridge SRAM | 0x019C | 0x1 | master titles | Number of times the final master match was won, 0-99 | u8 | likely |
| cartridge SRAM | 0x019D | 0x1 | leagues cleared | Leagues cleared in master-match mode, one bit per league (0x0F = all four) | bitflags | likely |
| cartridge SRAM | 0x019E | 0x1 | mm flags2 | Further master-match bit flags (bits 0-2 used) | bitflags | guessed |
| cartridge SRAM | 0x019F | 0x4 | mm per entry | Four per-entry bytes used by the master-match screens (meaning not identified) | u8 x4 | guessed |
| cartridge SRAM | 0x01A3 | 0x1 | mm stage | Master-match stage saved for resume (0-3 = leagues, 4 = final) | u8 | likely |
| cartridge SRAM | 0x01A4 | 0x1 | mm state a | Master-match screen state counter (meaning not identified) | u8 | guessed |
| cartridge SRAM | 0x01A5 | 0x1 | mm state b | Master-match counter set to 3 then counted down (meaning not identified) | u8 | guessed |
| cartridge SRAM | 0x01A6 | 0x6 | opponent order | The six professional opponents (IDs 4-9) in a random order chosen when a new game is started; used to pick master-match opponents | u8 x6 | confirmed |
| cartridge SRAM | 0x01AC | 0x2 | player rating | Player strength value, starts at 70 and is moved up or down after master-match games, kept between 40 and 100; also given to the table seats at game start | u16le | likely |
| cartridge SRAM | 0x01AE | 0x4 | league tries | Per-league counter increased on master-match games before the first title (meaning not fully identified) | u8 x4 | guessed |
| cartridge SRAM | 0x01B2 | 0x8 | league clear games | Per-league value: the games-played count at the time the league was cleared | u16le x4 | guessed |
| cartridge SRAM | 0x01BA | 0x2 | mm runs | Counter increased when a master-match run ends without advancing (meaning not fully identified); used in the rating formula with games played | u16le | guessed |
| cartridge SRAM | 0x01BC | 0x2 | stat games | Records (成績): games played to the end | u16le | likely |
| cartridge SRAM | 0x01BE | 0x4 | stat points total | Records: sum of the player's end-of-game point results | u32le (signed) | likely |
| cartridge SRAM | 0x01C2 | 0x2 | stat hands a | Records: hands in which a player flag was set (probably riichi declared) | u16le | guessed |
| cartridge SRAM | 0x01C4 | 0x2 | stat hands called | Records: hands in which the player called a tile (open hand) | u16le | guessed |
| cartridge SRAM | 0x01C6 | 0x2 | stat hands | Records: hands played | u16le | likely |
| cartridge SRAM | 0x01C8 | 0x8 | stat places | Records: number of games finished in 1st, 2nd, 3rd and 4th place | u16le x4 | likely |
| cartridge SRAM | 0x01D0 | 0x2 | stat wins | Records: hands won by the player | u16le | likely |
| cartridge SRAM | 0x01D2 | 0x2 | stat deal ins | Records: hands in which the player dealt into another player's win | u16le | likely |
| cartridge SRAM | 0x01D4 | 0x4 | stat win points | Records: total points won | u32le | likely |
| cartridge SRAM | 0x01D8 | 0x4 | stat deal in points | Records: total points paid on deal-ins | u32le | likely |
| cartridge SRAM | 0x01DC | 0x1 | stat best top streak | Records: longest run of 1st-place finishes | u8 | likely |
| cartridge SRAM | 0x01DD | 0x1 | stat best no last streak | Records: longest run of games without finishing last | u8 | likely |
| cartridge SRAM | 0x01DE | 0x1 | stat top streak | Records: current run of 1st-place finishes | u8 | likely |
| cartridge SRAM | 0x01DF | 0x1 | stat no last streak | Records: current run of games without finishing last | u8 | likely |
| cartridge SRAM | 0x01E0 | 0x2 | magic | Record marker 0x5200; a copy is only loaded when this is present | u16le | confirmed |
| cartridge SRAM | 0x01E2 | 0x2 | checksum | Checksum: minus the 16-bit sum of all other words in the record, so that all 0xEA words of the record add up to 0 (mod 0x10000) | u16le | confirmed |

## Saved fields (3)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10010-101e3 | 0x1d4 | sram_record_A | code 4800:1d51 rep movsb; diff test saves; recomputed checksum | 4800:1dcc |
| 0x101e4-103b7 | 0x1d4 | sram_record_B | code 4800:1d51; diff test saves; boot reads a test save (4800:1d47) | 4800:1dcc |
| 0x10410-10415 | 6 | sram_newest_index | code 4800:1cbf-1cd4, 4800:1dd5-1ddd; diff test saves | 4800:1dd5,4800:1c49,4800:1cf0 |

## Game code that changes saved values (13)

| Address | Name | Updates |
|---|---|---|
| 4800:1d51 (Ghidra 4000:9d51) | save_record | sram_record_A or sram_record_B,  sram_newest_index,  record trailer |
| 4800:1cbb (Ghidra 4000:9cbb) | load_record | sram_newest_index (repair/clear),  work_record |
| 4800:1c47 (Ghidra 4000:9c47) | new_game_defaults | work_record,  sram_newest_index |
| 4800:19fb (Ghidra 4000:99fb) | title_and_main_loop | work_record (via the routines it calls) |
| 4800:1de6 (Ghidra 4000:9de6) | enter_name_and_gender | player_name,  player_gender |
| 4800:1f07 (Ghidra 4000:9f07) | name_entry | player_name (8 bytes) |
| 4800:62ef (Ghidra 4000:e2ef) | settings_menu | options rec+0x0a..0x0f |
| 4800:772d (Ghidra 4000:f72d) | rules_screen | rules (16 bytes at [0x1e46]) |
| 4800:3a0d (Ghidra 4000:ba0d) | stats_after_hand | stat_hands,  stat_wins,  stat_deal_ins,  point sums,  stat_hands_a,  stat_hands_called |
| 4800:3bfa (Ghidra 4000:bbfa) | stats_after_game | stat_games,  stat_places,  stat_points_total,  streaks |
| 4800:443c (Ghidra 4000:c43c) | master_match_result | tickets reset,  player_rating,  leagues_cleared,  master_titles,  league counters,  opponent order,  mm state bytes |
| 5000:3aa6 | pack_hand_snapshot | suspend_hand (rec+0x86,  0x100 bytes) |
| 5000:2df0 / 5000:3820 | hand_start / log_action | (calls save_record) |
