# Glossary

Terms used on the game pages.

## Buttons (X1-X4, Y1-Y4, A, B, START)

The WonderSwan has two four-way button groups instead of a single d-pad. **X1-X4** is the left group: X1 up, X2 right, X3 down, X4 left. **Y1-Y4** is the second group: Y1 up, Y2 right, Y3 down, Y4 left. Games played with the console held upright use the Y group as the d-pad. **A**, **B** and **START** are the other buttons. "Hold Y2+Y4" means press both at once.

## IPS patch

A small file that lists bytes to change in a ROM. Apply it with any IPS patcher (for example Flips) to a copy of the ROM; see [How to apply a patch](How-to-apply-a-patch).

## CRC32 and SHA-256

Checksums of a whole file. If your ROM's CRC32 and SHA-256 match the ones on the page, it is exactly the ROM the patch was made for. Most patchers and many file tools show them.

## Retail ROM

The game data as it is on the original cartridge, unmodified. Revisions (Rev 1, Rev 2 ...) are later production versions with small changes; a patch only fits the revision it was made for.

## SRAM

Battery-backed memory on the cartridge where many games keep their saves. Emulators store it as a separate save file.

## EEPROM

Memory that keeps its contents without a battery. Some cartridges have one for saves, and the console itself has a small built-in EEPROM (owner name, settings) that games can use too.

## Addresses (c000:2837, 0x0500, 0x32078a)

Where something is. **segment:offset** (like `c000:2837`) is how the WonderSwan's CPU addresses memory: the linear address is segment x 16 + offset (c000:2837 = 0xC2837). Addresses from 0x20000 up show the cartridge ROM through the console's bank windows. A **RAM address** (like 0x0500) is a place in the console's internal RAM. A **ROM offset** (like 0x32078a) counts bytes from the start of the ROM file.

## Bank

The console sees only part of a large ROM at a time; the game switches which part (bank) is visible. Code in different banks can share the same CPU address.

## Checksum (in a save)

A number the game stores next to the save and recomputes when loading; if they differ, the save is treated as broken. A "16-bit sum" adds up the bytes.

## Frame

One screen refresh. The WonderSwan draws about 75.5 frames per second, so 1,500 frames are about 20 seconds.

## Reference emulator, our emulator

Our screenshots and timing come from Mesen 2, an accurate WonderSwan emulator, which we use as the reference. "Our emulator" is the one built into the ghidra-wonderswan extension for code analysis; the Emulation page compares the two.

## Library code (SDK)

Code that appears byte-for-byte in many games from different developers, such as a sound driver or save routines. It is believed to come from Bandai's development kit for licensed developers (no kit has been published, so this is inferred from the shared code).

## WonderGate

Bandai's mobile-phone adapter for the WonderSwan (sold in Japan from 2001), used by some games for downloads, rankings and messages. The service has been shut down.

