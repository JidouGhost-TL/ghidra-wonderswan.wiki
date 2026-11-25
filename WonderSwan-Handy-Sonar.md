# WonderSwan Handy Sonar

**Japanese title:** ワンダースワンハンディーソナー（わんだーすわんはんでぃーそなー）

<a href="images/wonderswan-handy-sonar/title-menus/f000182.png"><img src="images/wonderswan-handy-sonar/title-menus/f000182.png" width="224" alt="WonderSwan Handy Sonar screenshot"></a>

**WonderSwan Handy Sonar** (Japanese: ワンダースワンハンディーソナー) is a WonderSwan game. **Release:** Japan: 13 May 1999. It was probably developed and published by Bandai. The cartridge header declares no save memory. This page documents one cartridge version. **Version:** Japan, revision 2 ([retail ROM](Glossary#retail-rom) SHA-1 `a1691ef96097c409b56c77f1d4c731fbfb3f386b`).

**What's documented here:** screenshots and technical notes.

No hidden features, passwords or save format are documented for this game yet.

Contents: [Screenshots](#screenshots) · [Controls](#controls) · [Technical notes](#technical-notes) · back to [all games](Home)

## Screenshots

<a href="images/wonderswan-handy-sonar/opening/f000542.png"><img src="images/wonderswan-handy-sonar/opening/f000542.png" width="224" alt="WonderSwan Handy Sonar screenshot"></a> <a href="images/wonderswan-handy-sonar/opening/f001262.png"><img src="images/wonderswan-handy-sonar/opening/f001262.png" width="224" alt="WonderSwan Handy Sonar screenshot"></a> <a href="images/wonderswan-handy-sonar/opening/f004430.png"><img src="images/wonderswan-handy-sonar/opening/f004430.png" width="144" alt="WonderSwan Handy Sonar screenshot"></a> <a href="images/wonderswan-handy-sonar/opening/f005078.png"><img src="images/wonderswan-handy-sonar/opening/f005078.png" width="224" alt="WonderSwan Handy Sonar screenshot"></a> <a href="images/wonderswan-handy-sonar/opening/f006698.png"><img src="images/wonderswan-handy-sonar/opening/f006698.png" width="224" alt="WonderSwan Handy Sonar screenshot"></a> <a href="images/wonderswan-handy-sonar/opening/f022554.png"><img src="images/wonderswan-handy-sonar/opening/f022554.png" width="144" alt="WonderSwan Handy Sonar screenshot"></a>

Emulator screenshots of the unmodified game, from power-on and the first menus. All 27 pictures: [screenshot gallery](WonderSwan-Handy-Sonar-Screenshots).

## Sound

**Swankit sound CLI (Swankit v0.1.2+ / source build):**

```sh
swankit sound sdk-discover --rom "<rom>" --out-json "link.json" --json
swankit sound sdk-render --rom "<rom>" --auto-link --song 1 --ticks 2400 --out-json "meta.json" --out-wav "song.wav" --out-events "events.tsv"
```

## Controls

The game reads X3, X4, Y1, Y2, Y3, Y4, START. Its code checks START individually; X3, X4, Y1, Y2, Y3, Y4 are read but no individual check for them was found.

## Technical notes

For emulator developers and ROM hackers. Terms are explained in the [Glossary](Glossary).

- **Emulation:** we compared [our emulator](Glossary#reference-emulator-our-emulator) with Mesen 2 for the first 1,500 [frames](Glossary#frame) after power-on with scheduled START and A presses. The emulators took different code paths in this sample. This short comparison does not establish compatibility throughout the game. See [Emulation](Emulation).
- **[Library code](Glossary#library-code-sdk) shared with other WonderSwan games:**
  - Sound: SDK sound driver (volume slide step (fades a channel's volume up or down each tick)); sound driver data (volume lookup table plus eight vibrato patterns).

<details><summary>Library routines found in this ROM (1)</summary>

| Routine | ROM offset |
|---|---|
| sdk_sound_volume_slide | 0x0f1b91 |

</details>

- **Code analysis:** work in progress; 129 functions identified so far. How much of the game's code that covers is not known yet.
- **Button state in RAM:** `0155` (held|repeat, 1 byte), `0157` (held, 1 byte); bit values (hex): 1=Y1, 2=Y2, 4=Y3, 8=Y4, 10=X3, 20=X4.
- **ROM:** 1 MiB (8 Mbit), Bandai 2001 [mapper](Glossary#mapper-bandai-2001-and-2003); SHA-1 `a1691ef96097c409b56c77f1d4c731fbfb3f386b`.
- **Sources** for the release date and developer: [1](https://ja.wikipedia.org/wiki/ワンダースワンのゲームタイトル一覧) [2](https://en.wikipedia.org/wiki/List_of_WonderSwan_games).
