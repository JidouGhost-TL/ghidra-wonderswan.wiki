# Meitantei Conan: Yuugure no Oujo

**Japanese title:** 名探偵コナン 夕暮れの皇女（めいたんていこなん ゆうぐれのおうじょ）

<a href="images/meitantei-conan-yuugure-no-oujo/title-menus/f000238.png"><img src="images/meitantei-conan-yuugure-no-oujo/title-menus/f000238.png" width="224" alt="Meitantei Conan: Yuugure no Oujo screenshot"></a>

**Meitantei Conan: Yuugure no Oujo** (Japanese: 名探偵コナン 夕暮れの皇女) is a WonderSwan Color game. **Release:** Japan: 15 April 2001. It was developed by Tomcat System and published by Bandai. It saves to battery-backed [SRAM](Glossary#sram) on the cartridge (32 KB). This page documents one cartridge version. **Version:** Japan ([retail ROM](Glossary#retail-rom) SHA-1 `36d8bc2ce7920d940943358d48f056f81055ab34`).

**What's documented here:** hidden save transfer menu that work on the unmodified game; a map of the save data; screenshots and technical notes.

Contents: [Screenshots](#screenshots) · [Hidden features and debug menus](#hidden-features-and-debug-menus) · [Save data](#save-data) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/meitantei-conan-yuugure-no-oujo/opening/f000032.png"><img src="images/meitantei-conan-yuugure-no-oujo/opening/f000032.png" width="224" alt="Meitantei Conan: Yuugure no Oujo screenshot"></a> <a href="images/meitantei-conan-yuugure-no-oujo/title-menus/f000238.png"><img src="images/meitantei-conan-yuugure-no-oujo/title-menus/f000238.png" width="224" alt="Meitantei Conan: Yuugure no Oujo screenshot"></a> <a href="images/meitantei-conan-yuugure-no-oujo/title-menus/f001252.png"><img src="images/meitantei-conan-yuugure-no-oujo/title-menus/f001252.png" width="224" alt="Meitantei Conan: Yuugure no Oujo screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 10 pictures: [screenshot gallery](Meitantei-Conan-Yuugure-no-Oujo-Screenshots).

## Hidden features and debug menus

Some of these need a small [IPS patch](Glossary#ips-patch) to the game. Before patching, check that your copy is the same retail ROM the patches were made for: [CRC32](Glossary#crc32-and-sha-256) `9f6e3f8d`, SHA-256 `ef42b1090d4ac36ecf655401e197b57c74973d847c6494ec762041086998df28`. Then follow [How to apply a patch](How-to-apply-a-patch). Button names are explained in the [glossary](Glossary#buttons-x1-x4-y1-y4-a-b-start).

<table>
<tr><td><a href="#hidden-save-transfer-menu"><img src="images/meitantei-conan-yuugure-no-oujo/debug/cy-transfer-menu.png" width="224" alt="Hidden save transfer menu"><br><sub>Hidden save transfer menu</sub></a></td></tr>
</table>

### Hidden save transfer menu

**Hidden in the unmodified game** (no patch needed) · Tested in an emulator.

A hidden menu for copying the whole save memory to or from another console over a link cable: 全メモリ送信 (send all memory) and 全メモリ受信 (receive all memory). It works on the unmodified game with a large button combination at power-on; an optional patch opens it at every power-on.

**How to get there**:

1. Hold exactly Y2+Y3+Y4+X1+X2+X4+A+B (not Y1, X3 or START) while switching on, for about 3 seconds
2. Instead of the game, a menu with 全メモリ送信 (send all memory) and 全メモリ受信 (receive all memory) appears
3. Press X1/X3 to choose and press A
4. Sending: the game asks you to press START when the receiving WonderSwan is ready; START begins sending
5. Receiving: the game waits for the sender

**What you should see:** The send/receive menu; the START prompt, a blank window while sending, or the receiver waiting.

**How to leave:** Press B: the wait is cancelled and the game starts normally (CHECK OK / LOG ON, then the story).

<table>
<tr><td valign="top"><a href="images/meitantei-conan-yuugure-no-oujo/debug/cy-transfer-menu.png"><img src="images/meitantei-conan-yuugure-no-oujo/debug/cy-transfer-menu.png" width="224" alt="The transfer menu 全メモリ送信 / 全メモリ受信 after holding the button combination"></a><br><sub>The transfer menu 全メモリ送信 / 全メモリ受信 after holding the button combination</sub></td><td valign="top"><a href="images/meitantei-conan-yuugure-no-oujo/debug/cy-transfer-send-prompt.png"><img src="images/meitantei-conan-yuugure-no-oujo/debug/cy-transfer-send-prompt.png" width="224" alt="全メモリ送信: press START when the receiving console is ready"></a><br><sub>全メモリ送信: press START when the receiving console is ready</sub></td><td valign="top"><a href="images/meitantei-conan-yuugure-no-oujo/debug/cy-transfer-sending.png"><img src="images/meitantei-conan-yuugure-no-oujo/debug/cy-transfer-sending.png" width="224" alt="START begins sending (blank window; no second console connected)"></a><br><sub>START begins sending (blank window; no second console connected)</sub></td></tr>
<tr><td valign="top"><a href="images/meitantei-conan-yuugure-no-oujo/debug/cy-transfer-recv-cursor.png"><img src="images/meitantei-conan-yuugure-no-oujo/debug/cy-transfer-recv-cursor.png" width="224" alt="X3 moves the cursor to 全メモリ受信"></a><br><sub>X3 moves the cursor to 全メモリ受信</sub></td><td valign="top"><a href="images/meitantei-conan-yuugure-no-oujo/debug/cy-transfer-receiving.png"><img src="images/meitantei-conan-yuugure-no-oujo/debug/cy-transfer-receiving.png" width="224" alt="A on 全メモリ受信: waiting to receive"></a><br><sub>A on 全メモリ受信: waiting to receive</sub></td><td valign="top"><a href="images/meitantei-conan-yuugure-no-oujo/debug/cy-transfer-cancel-boot.png"><img src="images/meitantei-conan-yuugure-no-oujo/debug/cy-transfer-cancel-boot.png" width="224" alt="B cancels and the game starts normally (CHECK OK / LOG ON)"></a><br><sub>B cancels and the game starts normally (CHECK OK / LOG ON)</sub></td></tr>
</table>

## Save data


No checksum over the save blocks was found.

**What the save holds:** 5 fields are mapped; their meanings are not named yet.

**Detailed map of the saved fields traced so far: [Meitantei Conan: Yuugure no Oujo save map](Meitantei-Conan-Yuugure-no-Oujo-Save-map)**

## Controls

The game reads all eleven buttons (X1-X4, Y1-Y4, A, B and START).

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with no buttons pressed. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick); applies the channel on/off mask to the sound hardware; initialises/resets the sound system (clears all tracks, sets hardware defaults); stops sampled voice playback); sound driver data (volume lookup table plus eight vibrato patterns).
- **Code analysis:** our Ghidra analysis of this ROM currently identifies 1 functions. This is work in progress; how much of the game's code that covers is not known yet.
- **Button state in RAM:** `0102` (held, 2 bytes), `0104` (just pressed, 2 bytes); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X1, 20=X2, 40=X3, 80=X4, 200=START, 400=A, 800=B.
- **ROM:** 4 MB (32 Mbit), Bandai 2001 mapper; SHA-1 `36d8bc2ce7920d940943358d48f056f81055ab34`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_Color_games) [3](https://gamefaqs.gamespot.com/wsc/580699-meitantei-conan-yuugure-no-ouju/data) [4](https://wonderswan.fandom.com/wiki/List_of_WonderSwan_Color_titles).

<details><summary>Text found in the ROM (2 strings: other 2)</summary>

| ROM offset | Text |
|---|---|
| 0x204362 | WONDERSWANCONAN3WONDERSWANCONAN2 |
| 0x209cae | WONDERSWANCONAN3 |

</details>
