# Getting started with Swankit

## Get the version you need

Download the command-line archive for your operating system and architecture from [GitHub Releases](https://github.com/JidouGhost-TL/swankit/releases). [Version 0.1.1](https://github.com/JidouGhost-TL/swankit/releases/tag/v0.1.1) includes Linux x86-64, Windows x86-64, macOS Apple Silicon and macOS Intel builds. Extract the archive and open a terminal in the extracted folder to check the executable.

- On Linux or macOS, run `./swankit --version` and `./swankit --help`.
- On Windows, run `.\swankit.exe --version` and `.\swankit.exe --help` in PowerShell.

The release also includes a Linux x86-64 wheel for Python 3.11 and newer.

For a Rust project, run `cargo add swankit@0.1.0` to add the library with its default save support. See the [Rust API reference](https://docs.rs/swankit). The library is a dependency for your project and does not install the CLI executable.

To use the Python wheel, install the wheel file into your chosen Python environment with `python -m pip install --no-index WHEEL`. Replace `WHEEL` with the downloaded file. Python exposes a selection of the library's operations.

## Inspect a cartridge

In the following examples, `swankit` means the executable you just extracted. Replace capitalized argument names with your own paths. Use quotes if a path contains spaces.

```text
swankit info "ROM" --json
swankit detect "ROM" --json
```

`info` reports cartridge metadata, including the checksum result. `detect` looks for recognizable formats in the bytes. Some formats need a map or explicitly chosen decoder.

## Apply an IPS patch

Check the source revision and checksum shown on the game's page before applying a patch. Write the result to a separate file.

```text
swankit patch apply "PATCH" "ORIGINAL" --output "PATCHED"
```

See [How to apply a patch](How-to-apply-a-patch) for the checksum checks and [the Swankit overview](Swankit) for the save and asset guides.
