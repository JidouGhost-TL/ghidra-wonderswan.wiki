# Work with cartridge assets in Swankit

An [asset map](Asset-maps) lists data locations and formats for an exact cartridge image. Depending on the map, it can cover graphics, text, audio, or other data. A map's SHA-256 and size identify the image it describes.

## Verify and extract

Replace `ROM` with the path to your cartridge image, `MAP` with a Swankit asset map, and `OUTPUT-DIRECTORY` with a new output directory.

```text
swankit assets verify "ROM" "MAP" --json
swankit assets extract "ROM" "MAP" "OUTPUT-DIRECTORY" --json
```

The output format depends on the mapped item. For example, supported images are written as PNG, supported text as UTF-8, and other decoded items as bytes. Read the verification output before using the extracted files.

## Replace a mapped item

Use the item's ID from the map and an edited file in the same decoded representation.

```text
swankit assets replace "ROM" "MAP" --id ID --from "EDITED-ITEM" -o "NEW-ROM" --map-out "NEW-MAP"
swankit assets verify "NEW-ROM" "NEW-MAP" --json
```

Keep the new cartridge file and its returned map together for subsequent edits. If the new data exceeds its allocated space, replacement needs a declared free region and references the tool can update. Test the affected screen, sound or behavior after editing.

## Look for an unknown format

```text
swankit assets search "ROM" --json
```

Search returns candidate locations and format clues. Confirm a lead against the code that reads the bytes and an independently observed output before using it in a map. See [Common data formats](Common-Data-Formats) for common signatures and confirmation methods.

[Swankit overview](Swankit) · [Asset maps](Asset-maps) · [Glossary](Glossary)
