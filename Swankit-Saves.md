# Read and edit saves with Swankit

A save definition specifies stored values, the records that contain them, and any validity and checksum rules the tool can check. Browse [Save data](Save-Data) for game-specific layout notes.

## Choose and inspect a definition

Use the emulator's save settings or the export record to identify the game's cartridge save and the console's internal EEPROM. Keep the two backups separate. They can have the same file size. If the origin is unclear, make a fresh export of the save medium listed on the game's save page.

Use `detect` to see possible save media and definitions. It checks file size and the definitions' validity rules. Even one eligible match can belong to a different game or medium. `auto` uses a single eligible definition and refuses if there are none or several. For a file size shared by cartridge and console EEPROM, use the confirmed definition by name for `save set` and `save fix`.

Choose the definition for the confirmed game and save medium. Replace `DEFINITION` with that bundled ID or definition file, and `INPUT` with a copy of the confirmed backup. Decode the copy before editing.

```text
swankit detect "INPUT" --json
swankit save decode "DEFINITION" "INPUT" --json
```

Some definitions require explicit lookup tables or companion files supplied with `--context`.

## Change one value

Find the stored field's zero-based index and supported values in its definition. Replace `FIELD` and `VALUE`, and choose a new path for `OUTPUT`. Keep the original backup for comparison and restoration.

```text
swankit save set "DEFINITION" "INPUT" --field FIELD --value VALUE --output "OUTPUT"
swankit save decode "DEFINITION" "OUTPUT" --json
```

The editor checks declared ranges and value encodings. When the definition lists a copy group and the game expects those copies to agree, `--all-copies` edits the explicitly grouped copies together. The default edit also runs the definition's repair rules. `--no-repair` disables automatic repair while still requiring a usable result. `--skip-validation` bypasses semantic checks and the post-edit usability check, while storage bounds and byte encoding still apply. Use that override only on an experimental copy.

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

Repair can rewrite checksums or redundant records. A same-size export from the wrong medium can pass a named decode or repair. Decode the result, compare it to the original, then test a copy in the game. Game logic can impose additional conditions.

## Check individual records

A single save can hold several checksummed records. Compare the per-record flags in the decoded output before and after an edit. In [Digimon Adventure 02: D1 Tamers](Digimon-Adventure-02-D1-Tamers), either of two copies can have a matching checksum while the other fails. In [SD Gundam G Generation: Gather Beat](SD-Gundam-G-Generation-Gather-Beat), unused slots in a naturally played save can show failed checks even when a populated slot is valid. Use the game-specific save notes to interpret these flags before deciding whether to repair the file.

For a one-use suspend save, check that the restored file matches the backup byte for byte before booting. Then resume and confirm that the expected scene or game state appears. The game may consume the suspend record and change the file during this check.

[Swankit overview](Swankit) · [Save data](Save-Data) · [Glossary](Glossary)
