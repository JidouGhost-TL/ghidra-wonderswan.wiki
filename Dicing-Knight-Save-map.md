# Dicing Knight.: save map

Part of [Dicing Knight.](Dicing-Knight#save-data); all games: [Home](Home), [Save data](Save-Data).


**Cartridge SRAM file directory:** In the checked 256 KiB cartridge SRAM images, the `ram0` file directory is in bank 3 and the file contents are in bank 0. The directory uses 64-byte entries and allocates space in 128-byte blocks. Each entry records the file's actual length separately from its allocated space.
The 112-byte `dicedata.dat` file was all zero in all four checked original-game captures. Other named files occupied separate directory entries. The meanings of the gameplay fields remain open.

**Startup writes:** Earlier startup captures recorded working RAM at `0x2182`–`0x2310` and writes to cartridge SRAM at `0xE082` and `0xE083`.
These are initialization observations. They do not identify a gameplay field in the named file.
