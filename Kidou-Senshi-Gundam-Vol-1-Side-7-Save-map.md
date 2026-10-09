# Kidou Senshi Gundam Vol. 1: Side 7: save map

Part of [Kidou Senshi Gundam Vol. 1: Side 7](Kidou-Senshi-Gundam-Vol-1-Side-7#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Save layout (31 fields, 17 confirmed)

Where each value sits in the save memory itself, worked out from a real save made by playing. **Certainty:** *confirmed* = shown by comparing saves and by the game code; *likely* = one of the two; *guessed* = inferred. Offsets are hexadecimal from the start of the chip; sizes are in bytes. Unknown areas are listed, not hidden.

| Memory | Offset | Size | Field | Meaning | Format | Certainty |
|---|---|---|---|---|---|---|
| cartridge SRAM | 0x0000 | 32 | unused head | Not used by the save; cleared to zero when the cartridge memory is first set up | zero | confirmed |
| cartridge SRAM | 0x0020 | 16 | magic | Fixed text "Gundam1_1116_17" plus a zero byte. Checked at every power-on; if it does not match, the whole cartridge memory is wiped and the text is written again | ascii | confirmed |
| cartridge SRAM | 0x0030 | 1 | save present | 1 = a saved game exists. The title menu adds CONTINUE (cursor on it) only when this is not 0 | u8 | confirmed |
| cartridge SRAM | 0x0031 | 1 | episode | Current episode, 1-12 (the story chapter the game resumes in). After episode 12 is cleared it wraps back to 1 | u8 | confirmed |
| cartridge SRAM | 0x0032 | 1 | furthest episode | Highest episode reached, 1-12; 13 means the whole game has been cleared | u8 | confirmed |
| cartridge SRAM | 0x0033 | 1 | scene | Position inside the current episode (which part/scene the story is at); 0 at the start of an episode | u8 | guessed |
| cartridge SRAM | 0x0034 | 1 | game cleared | 1 once the game has been cleared (episode 1 again with furthest episode 13). Adds a third item to the title menu | u8 | likely |
| cartridge SRAM | 0x0035 | 1 | bonus record ok | 1 = the clear bonus record was written successfully to the console's own memory (see internal EEPROM rows). Checked at power-on to read that record back | u8 | confirmed |
| cartridge SRAM | 0x0036 | 1 | shooting level | Shooting skill level: 20 + shooting proficiency/100, max 99 | u8 | confirmed |
| cartridge SRAM | 0x0037 | 1 | melee level | Melee skill level: 20 + melee proficiency/100, max 99 | u8 | confirmed |
| cartridge SRAM | 0x0038 | 1 | reaction level | Reaction-speed skill level: 20 + reaction proficiency/100, max 99 | u8 | confirmed |
| cartridge SRAM | 0x0039 | 2 | shooting gain | Shooting points earned in the episode in progress; added to the total and reset to 0 when the episode ends (0 at a save point) | u16le | likely |
| cartridge SRAM | 0x003b | 2 | shooting total | Shooting proficiency (射撃熟練度) total, max 9999 | u16le | confirmed |
| cartridge SRAM | 0x003d | 2 | melee gain | Melee points earned in the episode in progress; reset when the episode ends | u16le | likely |
| cartridge SRAM | 0x003f | 2 | melee total | Melee proficiency (格闘熟練度) total, max 9999 | u16le | confirmed |
| cartridge SRAM | 0x0041 | 2 | reaction gain | Reaction-speed points earned in the episode in progress; reset when the episode ends | u16le | likely |
| cartridge SRAM | 0x0043 | 2 | reaction total | Reaction-speed proficiency (反応速度熟練度) total, max 9999 | u16le | confirmed |
| cartridge SRAM | 0x0045 | 2 | trust | Trust (信頼度) value; story branches compare it with 40/60/70/80/100 | u16le | confirmed |
| cartridge SRAM | 0x0047 | 1 | unlock a | Flag (0/1): unlocks an extra choice (entry 0x0f) in an in-game list; set when trust reaches 100 at a certain story point | u8 | likely |
| cartridge SRAM | 0x0048 | 1 | unlock b | Flag (0/1): unlocks an extra choice (entry 0x0e) in the same list. Set during episode 1 in this save | u8 | likely |
| cartridge SRAM | 0x0049 | 1 | unlock c | Flag (0/1): unlocks an extra choice (entry 0x11) in the same list | u8 | likely |
| cartridge SRAM | 0x004a | 1 | unlock d | Flag (0/1): another unlock flag tested with the ones above | u8 | likely |
| cartridge SRAM | 0x004b | 1 | unknown 4b | Unknown; 14 in the verified save | u8 | unknown |
| cartridge SRAM | 0x004c | 11 | unknown 4c | Unknown; all zero in the verified save | - | unknown |
| cartridge SRAM | 0x0057 | 2 | kills | Enemies shot down (撃墜数), max 999 | u16le | confirmed |
| cartridge SRAM | 0x0059 | 180 | event flags | Story/event flags, one byte each (0/1), flag n at offset 0x59+n. Each episode has a list of "event" flags (ROM table 4000:4de5, e.g. episode 1 = flags 3,4,5,8) counted for the EVENTS x/y line on the result screen | u8[180] | confirmed |
| cartridge SRAM | 0x010d | 221 | backup copy | Exact copy of 0x30-0x10c, written right after the main copy. Used to repair the main copy if it fails the load check; if both fail, the save is erased | copy | confirmed |
| cartridge SRAM | 0x01ea | 16 | unused gap | Not used; kept but never written | zero | likely |
| cartridge SRAM | 0x01fa | 32262 | work area | Not save data: scratch memory for the running game, cleared at every power-on | - | confirmed |
| built-in EEPROM | 0x0000 | 8 | shared order | Shared table for the console's own memory: age/order of the 7 shared game records below (used to pick which record to replace) | u8[7]+pad | likely |
| built-in EEPROM | 0x000c | 84 | shared records | 7 shared game records of 12 bytes (2-byte owner tag + 10 data bytes). This game uses tag 0x8000 and stores: shooting level, melee level, reaction level, all-events flag (1 if every event of all 12 episodes was seen), rest zero. Written only when the game is cleared, probably as a bonus for a later volume | u16le tag + 10 bytes | likely |

## Saved fields (5)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0xsram:0020 | 16 | save_magic | code d0a2:01f8; diff boot->a test save | d0a2:01ee (0273 path) |
| 0xsram:0030 | 221 | save_block | code f7c2:0340; diff test saves | f7c2:0340,f7c2:050e,f7c2:052b |
| 0xsram:010d | 221 | save_backup | code f7c2:0431/050e | f7c2:0431 |
| 0xsram:0034 | 1 | sv_game_cleared | code f7c2:0396,f7c2:110b | f7c2:0340 |
| 0xsram:0035 | 1 | sv_bonus_record_ok | code f7c2:041e, d0a2:03c3 | f7c2:0340 |

## Game code that changes saved values (14)

| Address | Name | Updates |
|---|---|---|
| f7c2:0340 | save_write | sram 0030-010c,  010d-01e9,  sram 0034/0035,  internal EEPROM record |
| f7c2:0443 | save_load_check | RAM 0f06-0f08,  0ae4-0b06,  142f-14e2 |
| f7c2:04fd | save_load | sram 0030-010c (restore from backup or clear) |
| f7c2:02e4 | count_episode_events | RAM 14e3/14e4 |
| f7c2:0541 | set_unlock_flags | sram 0047/0049 and backup 0124/0126 |
| d0a2:01ee | sram_init | sram 0000-7fff (wipe + magic) or 01fa-7fff |
| d0a2:03bf | bonus_record_read_at_boot | RAM 2538,  0f13 |
| d0a2:03f5 | new_game_init | RAM 0ae4-0b06,  0f06-0f08,  1379-14e5 |
| lin d6e88 | episode_end_tally | 0ae9/0aed/0af1 totals,  0ae4-0ae6 levels,  0f06/0f07 |
| d000:0018 | ieep_record_read | buffer |
| d000:003c | ieep_record_write | internal EEPROM shared slots |
| d05d:0431 | memcpy_cx | - |
| d149:000b | memcpy | - |
| d149:0029 | memset | - |
