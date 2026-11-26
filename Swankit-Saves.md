# Read and check saves with Swankit

A save definition specifies stored values, the records that contain them, and any validity and checksum rules the tool can check. Every bundled definition decodes and checks saves. Editing has been tested only for the values listed under [Tested edits](#tested-edits). Browse [Save data](Save-Data) for game-specific layout notes and each game's editing status.

## Choose and inspect a definition

Use the emulator's save settings or the export record to identify the game's cartridge save and the console's internal EEPROM. Keep the two backups separate. They can have the same file size. If the origin is unclear, make a fresh export of the save medium listed on the game's save page.

Use `detect` to see possible save media and definitions. It checks file size and the definitions' validity rules. Even one eligible match can belong to a different game or medium. `auto` uses a single eligible definition and refuses if there are none or several. For a file size shared by cartridge and console EEPROM, use the confirmed definition by name for `save set` and `save fix`.

Choose the definition for the confirmed game and save medium. Replace `DEFINITION` with that bundled ID or definition file, and `INPUT` with a copy of the confirmed backup. Decode the copy before editing.

```text
swankit detect "INPUT" --json
swankit save decode "DEFINITION" "INPUT" --json
```

Some definitions require explicit lookup tables or companion files supplied with `--context`.

## Tested edits

These are the only save edits that have been tested: Swankit made the edit, the game showed the change after a cold boot (in most cases also after saving again itself), and putting back the original backup restored the original state. 19 were tested with Swankit v0.1.1 and 61 only with a later build or save definition. Each covers the value and change shown; other values, other records and other changes are untested. Use the field index with `--field`, the value text shown with `--value`, and the bundled definition of that game. Some fields take a JSON list of bytes covering the whole field, such as `[0]` or `[1,0]`; a plain number is refused for them.

| Game | Value | Field | Tested change | Give as `--value` | Swankit | Option | Notes |
|---|---|---|---|---|---|---|---|
| [Another Heaven: Memory of Those Days](Another-Heaven-Memory-of-Those-Days#save-data) | Notebook entry 1 play time | 16 | 0:10 to 0:42 | `42` (and `42` for field 5) | v0.1.1 | – | Change field 5 (the overall play clock) to the same time as well; only the two edits together were tested. |
| [Armored Unit](Armored-Unit#save-data) | Music (BGM) | 3 | on (1) to off (0) | `[0]` | v0.1.1 | – | Restore from your backup: reversing the edit after the game has saved again does not undo the game's other changes. |
| [Battle Spirit: Digimon Frontier](Battle-Spirit-Digimon-Frontier#save-data) | Difficulty | 17 | Normal (1) to Hard (2) | `2` | v0.1.1 | – | – |
| [Engacho! for WonderSwan](Engacho-for-WonderSwan#save-data) | Computer level | 10 | 0 to 2 | `2` | v0.1.1 | – | Swankit v0.1.1 shows value 2 as unknown. |
| [Gekitou! Crush Gear Turbo: Gear Champion League](Gekitou-Crush-Gear-Turbo-Gear-Champion-League#save-data) | Club money (current record) | 16 | 3400 to 3500 | `3500` | v0.1.1 | – | – |
| [Gunpey EX](Gunpey-EX#save-data) | Suspended game scene | 40 | 5 to 10 | `10` | v0.1.1 | – | Use a cartridge EEPROM backup and name the definition: v0.1.1 also writes a same-size console EEPROM file without complaint. Continuing uses up the suspend save. |
| [Kinnikuman Nisei: Dream Tag Match](Kinnikuman-Nisei-Dream-Tag-Match#save-data) | AUTO SAVE option | 4 | OFF (0) to ON (2) | `[2]` | v0.1.1 | – | – |
| [Kurupara](Kurupara#save-data) | Problem progress | 8 | 2 to 1 | `[1,0]` | v0.1.1 | – | – |
| [Lode Runner for WonderSwan](Lode-Runner-for-WonderSwan#save-data) | MAP 2 tiles | 12 | one tile (row 2, column 4) from 0 to 5 | a JSON array of all 504 MAP 2 bytes, with item 60 (row 2, column 4) set to `5` | v0.1.1 | – | – |
| [Makaimura for WonderSwan](Makaimura-for-WonderSwan#save-data) | Option level | 7 | 1 to 2 | `2` | v0.1.1 | – | – |
| [Mobile WonderGate](Mobile-WonderGate#save-data) | Text encoding | 14 | Automatic (2) to S-JIS (0) | `0` | v0.1.1 | `--no-repair` | With the default repair, the game resets the setting to Automatic. |
| [One Piece: Niji no Shima Densetsu](One-Piece-Niji-no-Shima-Densetsu#save-data) | First voyage log name (slot 1) | 5 | アアアイ to イアアイ | `[91,0,90,0,90,0,91,0]` | v0.1.1 | – | – |
| [Robot Works](Robot-Works#save-data) | FILE 01 name | 3 | first two characters swapped | the 8 name bytes as a JSON array with the first two swapped; for the sample save `[115,80,115,115,115,115,115,115]` | v0.1.1 | – | – |
| [SD Gundam G Generation: Gather Beat](SD-Gundam-G-Generation-Gather-Beat#save-data) | Supply points, slot 1 | 5 | 0 to 34567 | `34567` | v0.1.1 | – | Stay at or below 999999: v0.1.1 also accepts larger values. |
| [Shanghai Pocket](Shanghai-Pocket#save-data) | Shanghai difficulty (LEVEL) | 5 | Hard (2) to Easy (0) | `0` | v0.1.1 | – | – |
| [Shougi Touryuumon](Shougi-Touryuumon#save-data) | Standard shogi move count | 15 | 4 to 6 | `6` | v0.1.1 | – | – |
| [Taikyoku Igo: Heisei Kiin](Taikyoku-Igo-Heisei-Kiin#save-data) | Black's clock in the suspended game | 33 | 7 to 4507 ticks | `4507` | v0.1.1 | – | Continuing uses up the suspend save. |
| [Tetris](Tetris#save-data) | Ghost Piece setting | 0 | ON (0) to OFF (1) | `1` | v0.1.1 | – | Use only 0 or 1: v0.1.1 also writes 2, which the game does not use. |
| [Uzumaki: Denshi Kaiki Hen](Uzumaki-Denshi-Kaiki-Hen#save-data) | Background brightness | 10 | Light (0) to Dark (1) | `1` | v0.1.1 | – | – |
| [Alchemist Marie & Elie: Futari no Atelier](Alchemist-Marie-and-Elie-Futari-no-Atelier#save-data) | slot.money | 14 | 5000 to 5100 | `5100` | a later build (not released yet) | – | Verified via 3-way cold boot (WRAM state diff and byte-exact restore). |
| [Arc the Lad: Kishin Fukkatsu](Arc-the-Lad-Kishin-Fukkatsu#save-data) | current music | 5 | byte[0]=0x0c to byte[0]=0x0d | `[13,0]` | a later build (not released yet) | – | Verified via 3-way cold boot (WRAM state diff and byte-exact restore). |
| [Bakusou Dekotora Densetsu for WonderSwan](Bakusou-Dekotora-Densetsu-for-WonderSwan#save-data) | route leg | 8 | 1 to 0 | `0` | a later build (not released yet) | – | Verified via 3-way cold boot (WRAM state diff and byte-exact restore). |
| [beatmania for WonderSwan](beatmania-for-WonderSwan#save-data) | practice_progress | 11 | 0 to 2 | `2` | a later build (not released yet) | – | Verified via 3-way cold boot (WRAM state diff and byte-exact restore). |
| [Cardcaptor Sakura: Sakura to Fushigi na Clow Card](Cardcaptor-Sakura-Sakura-to-Fushigi-na-Clow-Card#save-data) | title menu level | 27 | 1 to 2 | `2` | a later build (not released yet) | – | Verified via 3-way cold boot (WRAM state diff and byte-exact restore). |
| [Chaos Gear: Michibikareshi Mono](Chaos-Gear-Michibikareshi-Mono#save-data) | phase | 24 | 0 to 1 | `1` | a later build (not released yet) | – | Verified via 3-way cold boot (WRAM state diff and byte-exact restore). |
| [Digimon Anode/Cathode Tamer: Veedramon Version](Digimon-Anode-Cathode-Tamer-Veedramon-Version#save-data) | record: UP current | 22 | 0 to 8 | `8` | a later build (not released yet) | – | Verified via 3-way cold boot (visual screen diff and byte-exact restore). |
| [Digimon Tamers: Battle Spirit Ver. 1.5](Digimon-Tamers-Battle-Spirit-Ver-1-5#save-data) | cleared_mask | 1 | 0 to 15 | `15` | a later build (not released yet) | – | Verified via 3-way cold boot (WRAM state diff and byte-exact restore). |
| [Digimon Tamers: Brave Tamer](Digimon-Tamers-Brave-Tamer#save-data) | map_id | 21 | 0 to 5 | `5` | a later build (not released yet) | – | Verified via 3-way cold boot (visual screen diff and byte-exact restore). |
| [Digimon Ver. WonderSwan](Digimon-Ver-WonderSwan#save-data) | clock: hours | 12 | 12 to 13 | `13` | a later build (not released yet) | – | Verified via 3-way cold boot (visual screen diff and byte-exact restore). |
| [Digital Monster Card Game Ver. WonderSwan Color](Digital-Monster-Card-Game-Ver-WonderSwan-Color#save-data) | story_chapter | 23 | 0 to 1 | `1` | a later build (not released yet) | – | Verified via 3-way cold boot (WRAM state diff and byte-exact restore). |
| [Digital Monster Ver. WonderSwan](Digital-Monster-Ver-WonderSwan#save-data) | record state +00 | 21 | 0 to 5 | `5` | a later build (not released yet) | – | Verified via 3-way cold boot (visual screen diff and byte-exact restore). |
| [Digital Monster: D-Project](Digital-Monster-D-Project#save-data) | time of day | 6 | 0 to 1 | `1` | a later build (not released yet) | – | Verified via 3-way cold boot (WRAM state diff and byte-exact restore). |
| [Dokodemo Hamster](Dokodemo-Hamster#save-data) | mail_pending | 27 | 1 to 0 | `0` | a later build (not released yet) | – | Verified via 3-way cold boot (WRAM state diff and byte-exact restore). |
| [Fever: Sankyo Koushiki Pachinko Simulation for WonderSwan](Fever-Sankyo-Koushiki-Pachinko-Simulation-for-WonderSwan#save-data) | load_count | 2 | 8 to 9 | `9` | a later build (not released yet) | – | Verified via 3-way cold boot (WRAM state diff and byte-exact restore). |
| [Final Fantasy](Final-Fantasy#save-data) | steps | 22 | 53 to 333333 | `333333` | a later build (not released yet) | – | Verified via 3-way cold boot (visual screen diff and byte-exact restore). |
| [Final Fantasy IV](Final-Fantasy-IV#save-data) | play time hours | 11 | 0 to 1 | `1` | a later build (not released yet) | – | Verified via 3-way cold boot (visual screen diff and byte-exact restore). |
| [Flash Koibito-kun](Flash-Koibito-kun#save-data) | last chosen hero | 5 | 1 to 2 | `2` | a later build (not released yet) | – | Verified via 3-way cold boot (visual screen diff and byte-exact restore). |
| [Front Mission](Front-Mission#save-data) | suspend: turn number | 3 | 4 to 0 | `0` | a later build (not released yet) | – | Verified via 3-way cold boot (WRAM state diff and byte-exact restore). |
| [Gomoku Narabe & Reversi Touryuumon](Gomoku-Narabe-and-Reversi-Touryuumon#save-data) | background music | 1 | 1 to 0 | `[0]` | a later build (not released yet) | – | Verified via 3-way cold boot (WRAM state diff and byte-exact restore). |
| [Hanjuku Hero: Aa, Sekai yo Hanjuku Nare...!!](Hanjuku-Hero-Aa-Sekai-yo-Hanjuku-Nare#save-data) | resume_flag | 51 | 0 to 1 | `1` | a later build (not released yet) | – | Verified via 3-way cold boot (WRAM state diff and byte-exact restore). |
| [Hunter × Hunter: Greed Island](Hunter-x-Hunter-Greed-Island#save-data) | new-game flag byte | 3 | 16 to 17 | `[17]` | a later build (not released yet) | – | Verified via 3-way cold boot (WRAM state diff and byte-exact restore). |
| [Kaze no Klonoa: Moonlight Museum](Kaze-no-Klonoa-Moonlight-Museum#save-data) | in-vision flag | 17 | 0 to 255 | `255` | a later build (not released yet) | – | Verified via 3-way cold boot (visual screen diff and byte-exact restore). |
| [Keiba Yosou Shien Soft: Yosou Shinkaron](Keiba-Yosou-Shien-Soft-Yosou-Shinkaron#save-data) | active_logic_slot | 1 | 0 to 1 | `1` | a later build (not released yet) | – | Verified via 3-way cold boot (WRAM state diff and byte-exact restore). |
| [Kidou Senshi Gundam SEED](Kidou-Senshi-Gundam-SEED#save-data) | bonus rank | 5 | 0 to 1 | `1` | a later build (not released yet) | – | Verified via 3-way cold boot (WRAM state diff and byte-exact restore). |
| [Kidou Senshi Gundam Vol. 1: Side 7](Kidou-Senshi-Gundam-Vol-1-Side-7#save-data) | episode | 3 | 2 to 3 | `3` | a later build (not released yet) | – | Verified via 3-way cold boot (visual screen diff and byte-exact restore). |
| [Kidou Senshi Gundam Vol. 2: Jaburo](Kidou-Senshi-Gundam-Vol-2-Jaburo#save-data) | current episode | 3 | 16 to 17 | `17` | a later build (not released yet) | – | Verified via 3-way cold boot (visual screen diff and byte-exact restore). |
| [Kidou Senshi Gundam: Giren no Yabou Tokubetsu Hen: Aoki Hoshi no Hasha](Kidou-Senshi-Gundam-Giren-no-Yabou-Tokubetsu-Hen-Aoki-Hoshi-no-Hasha#save-data) | AP | 10 | 2000 to 2100 | `2100` | a later build (not released yet) | – | Verified via 3-way cold boot (WRAM state diff and byte-exact restore). |
| [Kiss yori...: Seaside Serenade](Kiss-yori-Seaside-Serenade#save-data) | profile: blood type | 17 | 1 to 2 | `2` | a later build (not released yet) | – | Verified via 3-way cold boot (WRAM state diff and byte-exact restore). |
| [Kosodate Quiz: Dokodemo My Angel](Kosodate-Quiz-Dokodemo-My-Angel#save-data) | missed_count | 31 | 5 to 0 | `0` | a later build (not released yet) | – | Verified via 3-way cold boot (WRAM state diff and byte-exact restore). |
| [Kyousouba Ikusei Simulation: Keiba](Kyousouba-Ikusei-Simulation-Keiba#save-data) | race_class | 18 | 1 to 0 | `0` | a later build (not released yet) | – | Verified via 3-way cold boot (WRAM state diff and byte-exact restore). |
| [Last Alive](Last-Alive#save-data) | bookmarked chapter | 3 | 0 to 1 | `1` | a later build (not released yet) | – | Verified via 3-way cold boot (visual screen diff and byte-exact restore). |
| [Mahjong Touryuumon](Mahjong-Touryuumon#save-data) | p1_money | 6 | 0 to 100 | `100` | a later build (not released yet) | – | Verified via 3-way cold boot (visual screen diff and byte-exact restore). |
| [Makai Toushi SaGa](Makai-Toushi-SaGa#save-data) | max_floor | 25 | 1 to 15 | `15` | a later build (not released yet) | – | Verified via 3-way cold boot (WRAM state diff and byte-exact restore). |
| [Meitantei Conan: Nishi no Meitantei Saidai no Kiki!?](Meitantei-Conan-Nishi-no-Meitantei-Saidai-no-Kiki#save-data) | progress | 24 | 0 to 2 | `2` | a later build (not released yet) | – | Verified via 3-way cold boot (visual screen diff and byte-exact restore). |
| [Moero!! Pro Yakyuu Rookies](Moero-Pro-Yakyuu-Rookies#save-data) | wins | 6 | 0 to 1 | `1` | a later build (not released yet) | – | Verified via 3-way cold boot (WRAM state diff and byte-exact restore). |
| [Nazo-Ou Pocket](Nazo-Ou-Pocket#save-data) | questions_seen | 43 | 0 to 1 | `1` | a later build (not released yet) | – | Verified via 3-way cold boot (WRAM state diff and byte-exact restore). |
| [Neon Genesis Evangelion: Shito Ikusei](Neon-Genesis-Evangelion-Shito-Ikusei#save-data) | clock_hours | 9 | 9 to 0 | `0` | a later build (not released yet) | – | Verified via 3-way cold boot (visual screen diff and byte-exact restore). |
| [Nihon Pro Mahjong Renmei Kounin: Tetsuman](Nihon-Pro-Mahjong-Renmei-Kounin-Tetsuman#save-data) | opt_bgm | 12 | 1 to 0 | `0` | a later build (not released yet) | `--all-copies` | Verified via 3-way cold boot (visual screen diff and byte-exact restore). |
| [O-chan no Oekaki Logic](O-chan-no-Oekaki-Logic#save-data) | story_chapter_seq | 21 | 0 to 1 | `1` | a later build (not released yet) | – | Verified via 3-way cold boot (WRAM state diff and byte-exact restore). |
| [Pro Mahjong Kiwame for WonderSwan](Pro-Mahjong-Kiwame-for-WonderSwan#save-data) | level progress | 3 | 0 to 1 | `1` | a later build (not released yet) | – | Verified via 3-way cold boot (WRAM state diff and byte-exact restore). |
| [Ring Infinity](Ring-Infinity#save-data) | extra menu unlock B | 7 | 0 to 1 | `1` | a later build (not released yet) | – | Verified via 3-way cold boot (visual screen diff and byte-exact restore). |
| [Rockman EXE N1 Battle](Rockman-EXE-N1-Battle#save-data) | game save: block number | 8 | 0 to 1 | `1` | a later build (not released yet) | – | Verified via 3-way cold boot (WRAM state diff and byte-exact restore). |
| [Romancing SaGa](Romancing-SaGa#save-data) | map_state_e05 | 48 | 10 to 0 | `0` | a later build (not released yet) | – | Verified via 3-way cold boot (WRAM state diff and byte-exact restore). |
| [Sangokushi II for WonderSwan](Sangokushi-II-for-WonderSwan#save-data) | hdr_players | 6 | 1 to 2 | `2` | a later build (not released yet) | – | Verified via 3-way cold boot (visual screen diff and byte-exact restore). |
| [SD Gundam G Generation: Mono-Eye Gundams](SD-Gundam-G-Generation-Mono-Eye-Gundams#save-data) | clear_flag | 37 | 0 to 1 | `1` | a later build (not released yet) | – | Verified via 3-way cold boot (WRAM state diff and byte-exact restore). |
| [SD Gundam: Operation U.C.](SD-Gundam-Operation-U-C#save-data) | resume.scenario | 3 | 1 to 10 | `10` | a later build (not released yet) | – | Verified via 3-way cold boot (WRAM state diff and byte-exact restore). |
| [Senkaiden Ni: TV Animation Senkaiden Houshin Engi Yori](Senkaiden-Ni-TV-Animation-Senkaiden-Houshin-Engi-Yori#save-data) | map id | 17 | 0 to 1 | `1` | a later build (not released yet) | – | Verified via 3-way cold boot (visual screen diff and byte-exact restore). |
| [Shaman King: Asu e no Ishi](Shaman-King-Asu-e-no-Ishi#save-data) | carryover_flag | 7 | 0 to 65535 | `65535` | a later build (not released yet) | – | Verified via 3-way cold boot (visual screen diff and byte-exact restore). |
| [Super Robot Taisen Compact 3](Super-Robot-Taisen-Compact-3#save-data) | b_cursor_y | 9 | 20 to 21 | `21` | a later build (not released yet) | – | Verified via 3-way cold boot (visual screen diff and byte-exact restore). |
| [Terrors](Terrors#save-data) | last_chapter | 3 | 1 to 2 | `2` | a later build (not released yet) | – | Verified via 3-way cold boot (WRAM state diff and byte-exact restore). |
| [Terrors 2](Terrors-2#save-data) | chapter | 2 | 0 to 12 | `12` | a later build (not released yet) | – | Verified via 3-way cold boot (visual screen diff and byte-exact restore). |
| [Time Bokan Series: Bokan Densetsu: Buta mo Odaterya Doronboo](Time-Bokan-Series-Bokan-Densetsu-Buta-mo-Odaterya-Doronboo#save-data) | current episode | 1 | 0 to 1 | `1` | a later build (not released yet) | – | Verified via 3-way cold boot (visual screen diff and byte-exact restore). |
| [Trump Collection 2: Bottom-Up Teki Sekai Isshuu no Tabi](Trump-Collection-2-Bottom-Up-Teki-Sekai-Isshuu-no-Tabi#save-data) | country | 6 | 0 to 1 | `1` | a later build (not released yet) | – | Verified via 3-way cold boot (visual screen diff and byte-exact restore). |
| [Trump Collection: Bottom-Up Teki Trump Seikatsu](Trump-Collection-Bottom-Up-Teki-Trump-Seikatsu#save-data) | exp | 5 | 100 to 250 | `250` | a later build (not released yet) | – | Verified via 3-way cold boot (WRAM state diff and byte-exact restore). |
| [Uchuu Senkan Yamato](Uchuu-Senkan-Yamato#save-data) | f1_days_left | 18 | 369 to 0 | `0` | a later build (not released yet) | – | Verified via 3-way cold boot (WRAM state diff and byte-exact restore). |
| [Wasabi Produce: Street Dancer](Wasabi-Produce-Street-Dancer#save-data) | continue saved | 25 | 0 to 1 | `1` | a later build (not released yet) | – | Verified via 3-way cold boot (visual screen diff and byte-exact restore). |
| [Wild Card](Wild-Card#save-data) | last_file | 2 | 1 to 2 | `2` | a later build (not released yet) | – | Verified via 3-way cold boot (visual screen diff and byte-exact restore). |
| [Wizardry Scenario 1: Proving Grounds of the Mad Overlord](Wizardry-Scenario-1-Proving-Grounds-of-the-Mad-Overlord#save-data) | message_speed | 40 | 9 to 10 | `10` | a later build (not released yet) | – | Verified via 3-way cold boot (WRAM state diff and byte-exact restore). |
| [X: Card of Fate](X-Card-of-Fate#save-data) | ward list row | 3 | 7 to 0 | `0` | a later build (not released yet) | – | Verified via 3-way cold boot (WRAM state diff and byte-exact restore). |
| [Digimon Adventure 02: D1 Tamers](Digimon-Adventure-02-D1-Tamers#save-data) | Player X position | 62 | 11 to 9 in both save copies | `9` | a later save definition (not released yet) | `--all-copies` | In Swankit v0.1.1, field 62 changes only the copy the game ignores when both copies are valid, so the edit has no effect. |

Every other bundled definition decodes and checks saves. Its fields are untested for editing: the game may ignore or reject a changed value, and restoring from a backup has not been checked. Each game's save notes show its editing status.

## Change one value

Change only a value listed under [Tested edits](#tested-edits), with the Swankit version and option shown there. Other bundled definitions decode and check saves, but their fields are untested for editing: the game may ignore or reject a change, and restoring from a backup has not been checked. Replace `FIELD` with the field index from the table and `VALUE` with the new value, and choose a new path for `OUTPUT`. Keep the original backup for comparison and restoration.

```text
swankit save set "DEFINITION" "INPUT" --field FIELD --value VALUE --output "OUTPUT"
swankit save decode "DEFINITION" "OUTPUT" --json
```

The editor checks declared ranges and value encodings. When the definition lists a copy group and the game expects those copies to agree, `--all-copies` edits the explicitly grouped copies together. The default edit also runs the definition's repair rules. `--no-repair` disables automatic repair while still requiring a usable result. `--skip-validation` bypasses semantic checks and the post-edit usability check, while storage bounds and byte encoding still apply. Use that override only on an experimental copy.

For the [Mobile WonderGate](Mobile-WonderGate#save-data) text encoding, add `--no-repair`. With the default repair, the game resets the setting to Automatic. For [Digimon Adventure 02: D1 Tamers](Digimon-Adventure-02-D1-Tamers#save-data), Swankit v0.1.1 field 62 changes only the copy the game ignores when both copies are valid, so the edit has no effect. The tested edit used a later definition that changes both copies.

For the [Tetris Ghost Piece setting](Tetris-Save-map), use `0` for `ON` and `1` for `OFF`. Swankit v0.1.1 can write `2` with a matching checksum. Decode reports that value as `INVALID(2)`. Before loading the edited cartridge EEPROM, run the decode command above and confirm that `options.ghost_piece.raw` matches your intended `0` or `1`.

## Worked example with Gather Beat

Use a copy of a natural cartridge SRAM save with slot 1 populated. Keep the original backup and any internal EEPROM file in a separate location. The [game page](SD-Gundam-G-Generation-Gather-Beat#save-data) has a matching sample and explains the in-game controls.

Run detection and copy the bundled ID for Gather Beat into the two commands in place of GATHER-BEAT-DEFINITION. A save of this size can match multiple games, so choose the Gather Beat entry by name.

```text
swankit detect "original.sram" --json
swankit save decode "GATHER-BEAT-DEFINITION" "original.sram" --json
swankit save set "GATHER-BEAT-DEFINITION" "original.sram" --field 5 --value 34567 --output "edited.sram" --json
```

Field 5 is supply points in slot 1. Use 34567 for this example. The documented maximum is 999999. The v0.1.1 bundled definition still accepts larger values.

Close the emulator, put the edited SRAM copy in its cartridge save location, and cold boot the game. Choose 続きから and look for 34567 under 補給ポイント in slot 1. Load that slot, press START on the tactical map, choose セーブ, select slot 1 and confirm はい. Cold boot again to verify the saved value. To restore, close the emulator, replace the cartridge save with the original backup, and cold boot to verify the original value. Restore any companion save file you originally backed up as well.

## Repair a damaged save

Confirm which medium the backup came from, use the matching definition explicitly, and choose a new output path.

```text
swankit save fix "DEFINITION" "DAMAGED" --output "REPAIRED"
```

Repair can rewrite checksums or redundant records. It does not make an untested edit safe. A same-size export from the wrong medium can pass a named decode or repair. Decode the result, compare it to the original, then test a copy in the game. Game logic can impose additional conditions.

## Check individual records

A single save can hold several checksummed records. Compare the per-record flags in the decoded output before and after an edit. In [Digimon Adventure 02: D1 Tamers](Digimon-Adventure-02-D1-Tamers), either of two copies can have a matching checksum while the other fails. In [SD Gundam G Generation: Gather Beat](SD-Gundam-G-Generation-Gather-Beat), unused slots in a naturally played save can show failed checks even when a populated slot is valid. Use the game-specific save notes to interpret these flags before deciding whether to repair the file.

For a one-use suspend save, check that the restored file matches the backup byte for byte before booting. Then resume and confirm that the expected scene or game state appears. The game may consume the suspend record and change the file during this check.

[Swankit overview](Swankit) · [Save data](Save-Data) · [Glossary](Glossary)
