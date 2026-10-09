# Digimon Anode/Cathode Tamer: Veedramon Version

**Japanese title:** none. English-language release for Asia; no Japanese release under this title (based on デジモンアドベンチャー アノードテイマー / カソードテイマー)

<a href="images/digimon-anode-cathode-tamer-veedramon-version/title-menus/f000384.png"><img src="images/digimon-anode-cathode-tamer-veedramon-version/title-menus/f000384.png" width="224" alt="Digimon Anode/Cathode Tamer: Veedramon Version screenshot"></a>

**Digimon Anode/Cathode Tamer: Veedramon Version** is a WonderSwan Color game. **Release:** Hong Kong: 18 September 2001 (date not certain). It was developed by SIMS and published by Bandai. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Hong Kong, English text ([retail ROM](Glossary#retail-rom) SHA-1 `7a6411cf8a4d91e8a4e0532779f11bdd25b92363`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/digimon-anode-cathode-tamer-veedramon-version/opening/f022566.png"><img src="images/digimon-anode-cathode-tamer-veedramon-version/opening/f022566.png" width="224" alt="Digimon Anode/Cathode Tamer: Veedramon Version screenshot"></a> <a href="images/digimon-anode-cathode-tamer-veedramon-version/title-menus/f000384.png"><img src="images/digimon-anode-cathode-tamer-veedramon-version/title-menus/f000384.png" width="224" alt="Digimon Anode/Cathode Tamer: Veedramon Version screenshot"></a> <a href="images/digimon-anode-cathode-tamer-veedramon-version/title-menus/f000498.png"><img src="images/digimon-anode-cathode-tamer-veedramon-version/title-menus/f000498.png" width="224" alt="Digimon Anode/Cathode Tamer: Veedramon Version screenshot"></a> <a href="images/digimon-anode-cathode-tamer-veedramon-version/title-menus/f001076.png"><img src="images/digimon-anode-cathode-tamer-veedramon-version/title-menus/f001076.png" width="224" alt="Digimon Anode/Cathode Tamer: Veedramon Version screenshot"></a> <a href="images/digimon-anode-cathode-tamer-veedramon-version/title-menus/f001128.png"><img src="images/digimon-anode-cathode-tamer-veedramon-version/title-menus/f001128.png" width="224" alt="Digimon Anode/Cathode Tamer: Veedramon Version screenshot"></a> <a href="images/digimon-anode-cathode-tamer-veedramon-version/title-menus/f001396.png"><img src="images/digimon-anode-cathode-tamer-veedramon-version/title-menus/f001396.png" width="224" alt="Digimon Anode/Cathode Tamer: Veedramon Version screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 9 pictures: [screenshot gallery](Digimon-Anode-Cathode-Tamer-Veedramon-Version-Screenshots).

## Controls

The game reads all eleven buttons ([X1-X4, Y1-Y4](Glossary#buttons-x1-x4-y1-y4-a-b-start), A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. Both emulators ran the same code in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **Code analysis:** our Ghidra analysis of this ROM currently identifies 18 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `0600` (held, 2 bytes), `0604` (held, 1 byte), `0605` (held, 1 byte), `0606` (changed, 1 byte), `0607` (changed, 1 byte), `0608` (held|changed, 1 byte), `0609` (held|changed, 1 byte), `0a44` (changed, 1 byte), `0a45` (changed, 1 byte), `0a46` (held, 1 byte), `0a47` (held, 1 byte), `0a48` (held|changed, 1 byte), `0a49` (held|changed, 1 byte), `10a44` (changed, 1 byte), `10a45` (changed, 1 byte), `10a46` (held, 1 byte), `10a47` (held, 1 byte), `10a48` (held|changed, 1 byte), `10a49` (held|changed, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 4 MB (32 Mbit), Bandai 2001 mapper; SHA-1 `7a6411cf8a4d91e8a4e0532779f11bdd25b92363`.
- **Sources** for the release date and developer: [1](https://en.wikipedia.org/wiki/Digimon_Adventure:_Anode/Cathode_Tamer) [2](https://www.mobygames.com/game/21273/digimon-anode-cathode-tamer-veedramon-version/releases/) [3](https://wikimon.net/Digimon_Adventure:_Anode/Cathode_Tamer).

<details><summary>Text found in the ROM (1 strings: title and build text 1)</summary>

| ROM offset | Text |
|---|---|
| 0x3c001c | USED WITH WONDER SWAN COLOR |

</details>
