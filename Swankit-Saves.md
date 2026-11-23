# Read and edit saves with Swankit

A save definition specifies stored values, the records that contain them, and any validity and checksum rules the tool can check. Browse [Save data](Save-Data) for game-specific layout notes.

## Choose and inspect a definition

Check the emulator’s save settings or the export record to confirm where the file came from. For a cartridge edit, use a copy of the intended game’s cartridge save. The console’s internal EEPROM can have the same size and yield a single detection match for a different game.

Use a bundled definition ID or the path to a matching Swankit definition. In the examples, replace `DEFINITION` with that ID or path and `INPUT` with a copy of your save.

```text
swankit detect "INPUT" --json
swankit save decode "DEFINITION" "INPUT" --json
```

You can pass `auto` as the decode definition when detection yields exactly one eligible match. Games can share media sizes and validity markers. If several definitions qualify, select the one for your game and save format. Some definitions require explicit lookup tables or companion files supplied with `--context`.

## Change one value

Find the stored field's zero-based index and supported values in its definition. Replace `FIELD`, `VALUE` and `OUTPUT` before running the command. Keep the original save so you can compare the two files or restore it later.

```text
swankit save set "DEFINITION" "INPUT" --field FIELD --value VALUE --output "OUTPUT"
swankit save decode "DEFINITION" "OUTPUT" --json
```

The editor checks declared ranges and value encodings. When the definition lists a copy group and the game expects those copies to agree, `--all-copies` edits the explicitly grouped copies together. The default edit also runs the definition's repair rules. `--no-repair` disables automatic repair while still requiring a usable result. `--skip-validation` bypasses semantic checks and the post-edit usability check, while storage bounds and byte encoding still apply. Use that override only on an experimental copy.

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

```text
swankit save fix "DEFINITION" "DAMAGED" --output "REPAIRED"
```

Repair follows the rules in the selected definition and can change checksum or redundant-record bytes. Decode the result, compare it to the original, then test a copy in the game. Game logic can impose additional conditions even when the saved record passes the definition's checks.

## Check individual records

A single save can hold several checksummed records. Compare the per-record flags in the decoded output before and after an edit. In [Digimon Adventure 02: D1 Tamers](Digimon-Adventure-02-D1-Tamers), either of two copies can have a matching checksum while the other fails. In [SD Gundam G Generation: Gather Beat](SD-Gundam-G-Generation-Gather-Beat), unused slots in a naturally played save can show failed checks even when a populated slot is valid. Use the game-specific save notes to interpret these flags before deciding whether to repair the file.

[Swankit overview](Swankit) · [Save data](Save-Data) · [Glossary](Glossary)
