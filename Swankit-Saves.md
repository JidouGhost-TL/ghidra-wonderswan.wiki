# Read and edit saves with Swankit

A save definition specifies stored values, the records that contain them, and any validity and checksum rules the tool can check. Browse [Save data](Save-Data) for game-specific layout notes.

## Choose and inspect a definition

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

## Repair a damaged save

```text
swankit save fix "DEFINITION" "DAMAGED" --output "REPAIRED"
```

Repair follows the rules in the selected definition and can change checksum or redundant-record bytes. Decode the result, compare it to the original, then test a copy in the game. Game logic can impose additional conditions even when the saved record passes the definition's checks.

## Check individual records

A single save can hold several checksummed records. Compare the per-record flags in the decoded output before and after an edit. In [Digimon Adventure 02: D1 Tamers](Digimon-Adventure-02-D1-Tamers), either of two copies can have a matching checksum while the other fails. In [SD Gundam G Generation: Gather Beat](SD-Gundam-G-Generation-Gather-Beat), unused slots in a naturally played save can show failed checks even when a populated slot is valid. Use the game-specific save notes to interpret these flags before deciding whether to repair the file.

[Swankit overview](Swankit) · [Save data](Save-Data) · [Glossary](Glossary)
