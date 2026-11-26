# Swankit

Swankit reads WonderSwan and WonderSwan Color cartridge data and helps you work with saves and mapped graphics, text and sound. Its command-line tool can check a cartridge, apply an IPS patch, decode a save using a definition, or extract the items listed in an asset map.

- [Install Swankit and try the CLI](Swankit-Getting-Started)
- [Real-game CLI examples](Swankit-Examples)
- [Read and check a save; tested edits](Swankit-Saves)
- [Find, extract and replace assets](Swankit-Assets)
- [How to mod graphics and text](How-to-mod-graphics-and-text)
- [How to mod saves](How-to-mod-saves)
- [How to unlock debug menus](How-to-unlock-debug-menus)

The [Rust library on crates.io](https://crates.io/crates/swankit) includes APIs for cartridge data, graphics, compression, text, sound, patches and saves. Its [API reference](https://docs.rs/swankit) documents the library types. [Download the command-line tool or Linux Python wheel from GitHub Releases](https://github.com/JidouGhost-TL/swankit/releases).

Start with a copy of your own cartridge or save. Use a new output path and retain the original. A [save definition](Save-Data) describes how a particular save is laid out. An [asset map](Asset-maps) describes where specific pieces of data are stored in one cartridge image. Both depend on the game format and version.
