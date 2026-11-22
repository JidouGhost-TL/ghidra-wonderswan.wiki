# ghidra-wonderswan

Welcome to the wiki for [ghidra-wonderswan](https://github.com/JidouGhost-TL/ghidra-wonderswan), an open-source Ghidra extension for studying Bandai WonderSwan and WonderSwan Color software. The wiki includes guides for the extension and Swankit, with research on the games.

## Using the extension

The extension adds a cartridge loader, the V30MZ CPU language, analyzers, an emulator, and graphics tools. Start with [Installation](Installation), then follow [Getting started](Getting-Started) to import a cartridge and inspect the results. The [extension overview](Extension-Home) links to the full guide; [FAQ and troubleshooting](FAQ) covers common problems.

## Using Swankit

[Swankit](Swankit) is a toolkit for checking cartridge images, reading and editing saves, and extracting or replacing mapped assets. The [getting started guide](Swankit-Getting-Started) covers the CLI, Rust library and Python wheel.

> **Scope of this wiki**
> **Covered:** hidden features, passwords, save formats, screenshots and the Ghidra extension; for a few games, [asset maps](Asset-maps) of where graphics and text are stored, with example patches that change them.
> Coverage varies by game and asset format. The game pages describe the available maps and save notes.

## Game research

Browse 204 cartridge versions of WonderSwan software: hidden debug menus and how to open them, passwords and cheat codes with their effects, save formats, and screenshots. Each game has its English and Japanese titles, with technical notes for emulator developers and people studying game code. Debug patches are small IPS files you apply to your own copy of the game. [About this wiki](About) explains the evidence and test labels, and the [Glossary](Glossary) explains the terms.

This is a research selection, not a complete library list. It includes commercial cartridges and WonderWitch or homebrew releases; revisions and regional builds count separately. Missing titles are not evidence that a game was never released.

**Browse by topic:** [Games by Japanese title](Japanese-Index) · [Debug menus](Debug-Menus) (84 versions) · [Passwords](Passwords) (18 versions) · [Save data](Save-Data) (141 versions) · [Asset maps](Asset-maps) (3 versions) · [Common data formats](Common-Data-Formats) · [Emulation](Emulation) · [Screenshots](Screenshots) · [How to apply a patch](How-to-apply-a-patch)

**How counts work:** each topic counts cartridge versions, once per version. Debug menus counts versions with at least one documented hidden-feature route or a patch with a route; unconfirmed leads and ruled-out leads are excluded. Passwords counts versions with a documented code-entry screen, including screens with no known usable code. Save data counts versions with a save format or partial save-map notes. An ×N label counts documented feature entries or code rows on that version's page, not distinct games.

## All games

Games are listed by their English title, with the Japanese title beside it; [Games by Japanese title](Japanese-Index) lists them in Japanese (gojūon) order. Labels: **Debug menus ×N** = documented features needing a patch with a route; **Hidden features ×N** = documented button or menu routes in the unmodified game (see the game page for test status). **Passwords ×N** = code rows, including untested or unenterable codes; **Password entry** = a screen with no known codes. **Save format** / **Save file + format** = a decoded layout, with a sample file where stated; **Save notes** = partial documentation. **Online (WonderGate)** = a documented feature using the mobile adapter, not a working service today; an unused library alone does not qualify. **Asset map** = a map of where the game's graphics and text are stored, with example patches that change them. **Link play (versus)** = two-player competition; **Link play (trade)** = exchanging records or items; **Link play (copy)** = transferring data. Link labels describe the game capability; check the page for whether it was demonstrated or inferred.

Jump to: [A](#a) [B](#b) [C](#c) [D](#d) [E](#e) [F](#f) [G](#g) [H](#h) [I](#i) [J](#j) [K](#k) [L](#l) [M](#m) [N](#n) [O](#o) [P](#p) [R](#r) [S](#s) [T](#t) [U](#u) [V](#v) [W](#w) [X](#x)

### A

| Game | Japanese title | System | Released | What's here |
|---|---|---|---|---|
| [Alchemist Marie & Elie: Futari no Atelier](Alchemist-Marie-and-Elie-Futari-no-Atelier) | マリー&エリー 〜ふたりのアトリエ〜 | Color | 2001 | **Save file + format** |
| [Anchorz Field](Anchorz-Field) | アンカーズ・フィールド | mono | 1999 | technical notes |
| [Another Heaven: Memory of Those Days](Another-Heaven-Memory-of-Those-Days) | アナザヘヴン〜memory of those days〜 | Color | 2000 | **Save file + format** · **Online (WonderGate)** |
| [Arc the Lad: Kishin Fukkatsu](Arc-the-Lad-Kishin-Fukkatsu) | アークザラッド 機神復活 | Color | 2002 | **Debug menus ×6** · **Save file + format** |
| [Armored Unit](Armored-Unit) | Armored Unit | mono | 1999 | **Debug menus ×4** · **Save file + format** · **Link play (versus)** |

### B

| Game | Japanese title | System | Released | What's here |
|---|---|---|---|---|
| [Bakusou Dekotora Densetsu for WonderSwan](Bakusou-Dekotora-Densetsu-for-WonderSwan) | 爆走デコトラ伝説 for ワンダースワン | mono | 1999 | **Debug menus ×1** · **Save file + format** |
| [Battle Spirit: Digimon Frontier](Battle-Spirit-Digimon-Frontier) | バトルスピリット デジモンフロンティア | Color | 2002 | **Save file + format** · **Link play (versus)** |
| [beatmania for WonderSwan](beatmania-for-WonderSwan) | beatmania for WonderSwan | mono | 1999 | **Hidden features ×3** · **Save file + format** · **Link play (versus)** |
| [Blue Wing Blitz](Blue-Wing-Blitz) | ブルーウィングブリッツ | Color | 2001 | **Save file + format** |
| [Buffers Evolution](Buffers-Evolution) | BUFFERS EVOLUTION | mono | 1999 | **Online (WonderGate)** |

### C

| Game | Japanese title | System | Released | What's here |
|---|---|---|---|---|
| [Cardcaptor Sakura: Sakura to Fushigi na Clow Card](Cardcaptor-Sakura-Sakura-to-Fushigi-na-Clow-Card) | カードキャプターさくら 〜さくらとふしぎなクロウカード〜 | mono | 1999 | **Debug menus ×1** · **Save file + format** · **Asset map** · **Link play (versus)** |
| [Chaos Gear: Michibikareshi Mono](Chaos-Gear-Michibikareshi-Mono) | カオスギア 〜導かれし者〜 | mono | 1999 | **Save file + format** · **Link play (trade)** |
| [Chocobo no Fushigi na Dungeon for WonderSwan](Chocobo-no-Fushigi-na-Dungeon-for-WonderSwan) | チョコボの不思議なダンジョン for ワンダースワン | mono | 1999 | technical notes |
| [Chou Aniki: Otoko no Tamafuda](Chou-Aniki-Otoko-no-Tamafuda) | 超兄貴 男の魂札 | mono | 2000 | **Debug menus ×2** · **Link play (versus)** |
| [Chou Denki Card Battle: Youfu Makai](Chou-Denki-Card-Battle-Youfu-Makai) | KAPPA GAMES 超伝奇カードバトル「妖符魔界」菊地秀行 | mono | 1999 | **Save notes** · **Link play (versus)** |
| [Clock Tower for WonderSwan](Clock-Tower-for-WonderSwan) | クロックタワー for ワンダースワン | mono | 1999 | technical notes |
| [Crazy Climber](Crazy-Climber) | クレイジークライマー | mono | 1999 | technical notes |

### D

| Game | Japanese title | System | Released | What's here |
|---|---|---|---|---|
| [D's Garage 21 Koubo Game: Tane o Maku Tori](Ds-Garage-21-Koubo-Game-Tane-o-Maku-Tori) | D's Garage21 公募ゲーム たねをまく鳥 | mono | 1999 | **Save notes** · **Online (WonderGate)** · **Link play (versus)** |
| [Dark Eyes: Battle Gate](Dark-Eyes-Battle-Gate) | ダークアイズ 〜バトルゲート〜 | Color | 2001 | **Passwords ×1** · **Online (WonderGate)** · **Link play (versus)** |
| [Densha de Go!](Densha-de-Go) | 電車でGO! | mono | 1999 | technical notes |
| [Densha de Go! 2](Densha-de-Go-2) | 電車でGO!2 | mono | 1999 | **Debug menus ×2** |
| [Dicing Knight.](Dicing-Knight) | Dicing Knight. | Color | 2004 | **Save notes** · **WonderWitch retail release** |
| [Digimon Adventure (Campaign Limited Version)](Digimon-Adventure-Campaign-Limited-Version) | デジモンアドベンチャー キャンペーン限定バージョン | mono | release date unknown | **Save file + format** · **Link play (trade)** |
| [Digimon Adventure 02: D1 Tamers](Digimon-Adventure-02-D1-Tamers) | デジモンアドベンチャー02 ディーワンテイマーズ | Color | 2000 | **Save file + format** · **Online (WonderGate)** |
| [Digimon Adventure 02: Tag Tamers](Digimon-Adventure-02-Tag-Tamers) | デジモンアドベンチャー02 タッグテイマーズ | mono | 2000 | **Passwords ×4** · **Save file + format** |
| [Digimon Adventure: Anode Tamer](Digimon-Adventure-Anode-Tamer) | デジモンアドベンチャー アノードテイマー | mono | 1999 (uncertain) | **Save file + format** · **Link play (trade)** |
| [Digimon Adventure: Cathode Tamer](Digimon-Adventure-Cathode-Tamer) | デジモンアドベンチャー カソードテイマー | mono | 2000 | **Debug menus ×1** · **Save file + format** · **Link play (trade)** |
| [Digimon Anode/Cathode Tamer: Veedramon Version](Digimon-Anode-Cathode-Tamer-Veedramon-Version) | – | Color | 2001 (uncertain) | **Save file + format** · **Link play (trade)** |
| [Digimon Tamers: Battle Spirit](Digimon-Tamers-Battle-Spirit) | デジモンテイマーズ バトルスピリット | Color | Japan: 2001; Korea: release date unknown | **Link play (versus)** |
| [Digimon Tamers: Battle Spirit Ver. 1.5](Digimon-Tamers-Battle-Spirit-Ver-1-5) | デジモンテイマーズ バトルスピリットVer.1.5 | Color | 2002 | **Save notes** · **Link play (versus)** |
| [Digimon Tamers: Brave Tamer](Digimon-Tamers-Brave-Tamer) | デジモンテイマーズ ブレイブテイマー | Color | 2001 | **Save file + format** · **Online (WonderGate)** |
| [Digimon Tamers: Digimon Medley](Digimon-Tamers-Digimon-Medley) | デジモンテイマーズ デジモンメドレー | Color | 2001 | technical notes |
| [Digimon Ver. WonderSwan](Digimon-Ver-WonderSwan) | デジタルモンスター Ver. ワンダースワン | mono | release date unknown | **Debug menus ×1** · **Save file + format** |
| [Digital Monster Card Game Ver. WonderSwan Color](Digital-Monster-Card-Game-Ver-WonderSwan-Color) | デジタルモンスター カードゲーム Ver. WonderSwanColor | Color | 2002 | **Debug menus ×2** · **Save file + format** · **Link play (versus)** |
| [Digital Monster Ver. WonderSwan](Digital-Monster-Ver-WonderSwan) | デジタルモンスター Ver. ワンダースワン | mono | 1999 | **Save file + format** |
| [Digital Monster: D-Project](Digital-Monster-D-Project) | デジタルモンスター ディープロジェクト | Color | 2002 | **Debug menus ×1** · **Save file + format** · **Link play (versus)** |
| [Digital Partner](Digital-Partner) | デジタルパートナー | mono | 2000 | **Debug menus ×8** · **Save file + format** · **Link play (trade)** |
| [Dokodemo Hamster](Dokodemo-Hamster) | どこでもハムスター | mono | 2000 | **Save file + format** |
| [Dokodemo Hamster 3](Dokodemo-Hamster-3) | どこでもハムスター3 | Color | 2000 | technical notes |
| [Dragon Ball](Dragon-Ball) | ドラゴンボール | Color | 2003 | **Passwords ×3** · **Save file + format** |

### E

| Game | Japanese title | System | Released | What's here |
|---|---|---|---|---|
| [Engacho! for WonderSwan](Engacho-for-WonderSwan) | Engacho! for ワンダースワン | mono | 1999 | **Hidden features ×1** · **Save file + format** · **Link play (versus)** |

### F

| Game | Japanese title | System | Released | What's here |
|---|---|---|---|---|
| [Fever: Sankyo Koushiki Pachinko Simulation for WonderSwan](Fever-Sankyo-Koushiki-Pachinko-Simulation-for-WonderSwan) | FEVER SANKYO公式パチンコシミュレーション for ワンダースワン | mono | 1999 | **Save notes** |
| [Final Fantasy](Final-Fantasy) | ファイナルファンタジー | Color | 2000 | **Debug menus ×1** · **Save file + format** |
| [Final Fantasy II](Final-Fantasy-II) | ファイナルファンタジーII | Color | 2001 (uncertain) | technical notes |
| [Final Fantasy IV](Final-Fantasy-IV) | ファイナルファンタジーIV | Color | 2002 | **Debug menus ×1** · **Save file + format** |
| [Final Lap 2000](Final-Lap-2000) | ファイナルラップ2000 | mono | 2000 | **Debug menus ×1** · **Online (WonderGate)** · **Link play (copy)** |
| [Final Lap Special](Final-Lap-Special) | ファイナルラップスペシャル | Color | 2001 | **Debug menus ×1** · **Link play (versus)** |
| [Fire Pro Wrestling for WonderSwan](Fire-Pro-Wrestling-for-WonderSwan) | ファイヤープロレスリング for ワンダースワン | mono | 2000 | **Hidden features ×2** · **Save notes** · **Link play (versus)** |
| [Fishing Freaks: Bass Rise for WonderSwan](Fishing-Freaks-Bass-Rise-for-WonderSwan) | FISHING FREAKS Bass Rise for WonderSwan | mono | 2000 | **Save file + format** · **Link play (versus)** |
| [Flash Koibito-kun](Flash-Koibito-kun) | FLASH 恋人クン | Color | 2000 | **Save file + format** |
| [Front Mission](Front-Mission) | FRONT MISSION | Color | 2002 | **Debug menus ×1** · **Hidden features ×1** · **Password entry** · **Save file + format** · **Link play (trade)** |

### G

| Game | Japanese title | System | Released | What's here |
|---|---|---|---|---|
| [Ganso Jajamaru-kun](Ganso-Jajamaru-kun) | 元祖じゃじゃ丸くん | mono | 1999 | **Debug menus ×1** |
| [Gekitou! Crush Gear Turbo: Gear Champion League](Gekitou-Crush-Gear-Turbo-Gear-Champion-League) | 激闘!クラッシュギアTURBO ギアチャンピオンリーグ | Color | 2002 | **Save file + format** |
| [Gensoumaden Saiyuki Retribution: Hi no Ataru Basho de](Gensoumaden-Saiyuki-Retribution-Hi-no-Ataru-Basho-de) | 幻想魔伝最遊記 Retribution 〜陽のあたる場所で〜 | Color | 2001 | technical notes |
| [Glocal Hexcite](Glocal-Hexcite) | グローカルヘキサイト | mono | 2000 | **Debug menus ×1** |
| [Golden Axe](Golden-Axe) | ゴールデンアックス | Color | 2002 | **Debug menus ×1** · **Hidden features ×1** · **Link play (versus)** |
| [Gomoku Narabe & Reversi Touryuumon](Gomoku-Narabe-and-Reversi-Touryuumon) | 五目並べ&リバーシ 登龍門 | mono | 2000 | **Debug menus ×3** · **Save file + format** · **Link play (versus)** |
| [Gorakuou Tango!](Gorakuou-Tango) | 語楽王 TANGO! | mono | 1999 | **Hidden features ×1** · **Save notes** |
| [Gransta Chronicle](Gransta-Chronicle) | グランスタ クロニクル | Color | 2002 | **Hidden features ×1** · **Save file + format** · **Link play (trade)** |
| [Guilty Gear Petit](Guilty-Gear-Petit) | GUILTY GEAR PETIT | Color | 2001 | **Link play (versus)** |
| [Guilty Gear Petit 2](Guilty-Gear-Petit-2) | GUILTY GEAR PETIT2 | Color | 2001 | **Save notes** |
| [Gunpey](Gunpey) | GUNPEY | mono | 1999 | **Debug menus ×4** · **Link play (versus)** |
| [Gunpey EX](Gunpey-EX) | GUNPEY EX | Color | 2000 | **Save file + format** · **Online (WonderGate)** · **Link play (versus)** |

### H

| Game | Japanese title | System | Released | What's here |
|---|---|---|---|---|
| [Hanafuda Shiyouyo](Hanafuda-Shiyouyo) | 花札しようよ | mono | 2000 | **Save file + format** · **Link play (versus)** |
| [Hanjuku Hero: Aa, Sekai yo Hanjuku Nare...!!](Hanjuku-Hero-Aa-Sekai-yo-Hanjuku-Nare) | 半熟英雄 ああ、世界よ半熟なれ…!! | Color | 2002 | **Save file + format** |
| [Harobots](Harobots) | Harobots 〜ハロボッツ〜 | mono | 1999 | **Save notes** · **Link play (copy)** |
| [Hataraku Chocobo](Hataraku-Chocobo) | はたらくチョコボ | Color | 2000 | **Save file + format** · **Link play (trade)** |
| [Hunter × Hunter: Greed Island](Hunter-x-Hunter-Greed-Island) | HUNTER×HUNTER G・I | Color | 2003 | **Debug menus ×4** · **Hidden features ×3** · **Passwords ×251** · **Save file + format** |
| [Hunter × Hunter: Ishi o Tsugu Mono](Hunter-x-Hunter-Ishi-o-Tsugu-Mono) | HUNTER×HUNTER 〜意志を継ぐ者〜 | mono | 2000 | **Debug menus ×1** · **Hidden features ×5** · **Passwords ×431** · **Save notes** |
| [Hunter × Hunter: Michibikareshi Mono](Hunter-x-Hunter-Michibikareshi-Mono) | HUNTER×HUNTER 〜導かれし者〜 | Color | 2001 | **Debug menus ×6** · **Passwords ×35** · **Save file + format** |
| [Hunter × Hunter: Sorezore no Ketsui](Hunter-x-Hunter-Sorezore-no-Ketsui) | HUNTER×HUNTER 〜それぞれの決意〜 | Color | 2001 | **Debug menus ×3** · **Hidden features ×1** · **Passwords ×30** · **Save file + format** |

### I

| Game | Japanese title | System | Released | What's here |
|---|---|---|---|---|
| [Inuyasha: Fuuun Emaki](Inuyasha-Fuuun-Emaki) | 犬夜叉 〜風雲絵巻〜 | Color | 2002 | **Debug menus ×1** · **Save file + format** · **Link play (versus)** |
| [Inuyasha: Kagome no Sengoku Nikki](Inuyasha-Kagome-no-Sengoku-Nikki) | 犬夜叉 〜かごめの戦国日記〜 | Color | 2001 | technical notes |
| [Inuyasha: Kagome no Yume Nikki](Inuyasha-Kagome-no-Yume-Nikki) | 犬夜叉 〜かごめの夢日記〜 | Color | 2002 | **Hidden features ×1** |

### J

| Game | Japanese title | System | Released | What's here |
|---|---|---|---|---|
| [Judgement Silversword: Rebirth Edition](Judgement-Silversword-Rebirth-Edition) | JUDGEMENT SILVERSWORD -Rebirth Edition- | Color | 2004 | **WonderWitch retail release** |

### K

| Game | Japanese title | System | Released | What's here |
|---|---|---|---|---|
| [Kakutou Ryouri Densetsu Bistro Recipe: Wonder Battle Hen](Kakutou-Ryouri-Densetsu-Bistro-Recipe-Wonder-Battle-Hen) | 格闘料理伝説ビストロレシピ 〜ワンダーバトル編〜 | mono | 1999 | **Save file + format** |
| [Kaze no Klonoa: Moonlight Museum](Kaze-no-Klonoa-Moonlight-Museum) | 風のクロノア ムーンライトミュージアム | mono | 1999 | **Debug menus ×1** · **Save file + format** |
| [Keiba Yosou Shien Soft: Yosou Shinkaron](Keiba-Yosou-Shien-Soft-Yosou-Shinkaron) | 競馬予想支援ソフト 予想進化論 | mono | 1999 | **Save file + format** |
| [Kidou Senshi Gundam SEED](Kidou-Senshi-Gundam-SEED) | 機動戦士ガンダムSEED | Color | 2003 | **Save file + format** |
| [Kidou Senshi Gundam Vol. 1: Side 7](Kidou-Senshi-Gundam-Vol-1-Side-7) | 機動戦士ガンダムVol.1 SIDE7 | Color | 2001 | **Save file + format** · **Online (WonderGate)** |
| [Kidou Senshi Gundam Vol. 2: Jaburo](Kidou-Senshi-Gundam-Vol-2-Jaburo) | 機動戦士ガンダムVol.2 JABURO | Color | 2001 | **Save file + format** · **Online (WonderGate)** |
| [Kidou Senshi Gundam Vol. 3: A Baoa Qu](Kidou-Senshi-Gundam-Vol-3-A-Baoa-Qu) | 機動戦士ガンダムVol.3 A BAOA QU | Color | 2002 | **Save notes** · **Online (WonderGate)** · **Asset map** |
| [Kidou Senshi Gundam: Giren no Yabou Tokubetsu Hen: Aoki Hoshi no Hasha](Kidou-Senshi-Gundam-Giren-no-Yabou-Tokubetsu-Hen-Aoki-Hoshi-no-Hasha) | 機動戦士ガンダム ギレンの野望 特別編 蒼き星の覇者 | Color | 2003 | **Save file + format** |
| [Kinnikuman Nisei: Choujin Seisenshi](Kinnikuman-Nisei-Choujin-Seisenshi) | キン肉マンII世 超人聖戦史 | Color | 2003 | **Debug menus ×3** · **Link play (versus)** |
| [Kinnikuman Nisei: Dream Tag Match](Kinnikuman-Nisei-Dream-Tag-Match) | キン肉マンII世 ドリームタッグマッチ | Color | 2002 | **Save file + format** · **Link play (versus)** |
| [Kiss yori...: Seaside Serenade](Kiss-yori-Seaside-Serenade) | KISSより… 〜Seaside Serenade〜 | mono | 1999 | **Save file + format** |
| [Kosodate Quiz: Dokodemo My Angel](Kosodate-Quiz-Dokodemo-My-Angel) | 子育てクイズ どこでもマイエンジェル | mono | 1999 | **Debug menus ×1** · **Save file + format** · **Link play (copy)** |
| [Kurupara](Kurupara) | くるパラ | Color | 2001 | **Hidden features ×1** · **Save file + format** · **Link play (versus)** |
| [Kyousouba Ikusei Simulation: Keiba](Kyousouba-Ikusei-Simulation-Keiba) | 競走馬育成シミュレーション KEIBA | mono | 1999 | **Passwords ×1** · **Save file + format** · **Link play (versus)** |

### L

| Game | Japanese title | System | Released | What's here |
|---|---|---|---|---|
| [Langrisser Millennium WS: The Last Century](Langrisser-Millennium-WS-The-Last-Century) | ラングリッサーミレニアム WS 〜The Last Century〜 | mono | 2000 | **Save file + format** |
| [Last Alive](Last-Alive) | LAST ALIVE | Color | 2001 | **Debug menus ×1** · **Save file + format** · **Online (WonderGate)** |
| [Last Stand](Last-Stand) | LAST STAND ラストスタンド | mono | 1999 | **Debug menus ×2** · **Save file + format** |
| [Lode Runner for WonderSwan](Lode-Runner-for-WonderSwan) | ロードランナー for ワンダースワン | mono | 2000 | **Save file + format** · **Online (WonderGate)** |

### M

| Game | Japanese title | System | Released | What's here |
|---|---|---|---|---|
| [Macross: True Love Song](Macross-True-Love-Song) | 超時空要塞マクロス 〜トゥルー・ラブソング〜 | mono | 2000 | **Save file + format** |
| [Magical Drop for WonderSwan](Magical-Drop-for-WonderSwan) | マジカルドロップ for ワンダースワン | mono | 1999 | **Debug menus ×2** · **Link play (versus)** |
| [Mahjong Touryuumon](Mahjong-Touryuumon) | 麻雀登龍門 | mono | 1999 | **Debug menus ×2** · **Save file + format** · **Link play (versus)** |
| [Makai Toushi SaGa](Makai-Toushi-SaGa) | 魔界塔士Sa・Ga | Color | 2002 | **Save file + format** |
| [Makaimura for WonderSwan](Makaimura-for-WonderSwan) | 魔界村 for ワンダースワン | mono | 1999 | **Debug menus ×1** · **Passwords ×49** · **Save file + format** |
| [Medarot Perfect Edition: Kabuto Version](Medarot-Perfect-Edition-Kabuto-Version) | メダロット・パーフェクトエディション カブトバージョン | mono | 1999 | **Debug menus ×1** |
| [Medarot Perfect Edition: Kuwagata Version](Medarot-Perfect-Edition-Kuwagata-Version) | メダロット・パーフェクトエディション クワガタバージョン | mono | 1999 | technical notes |
| [Meitantei Conan: Majutsushi no Chousenjou!](Meitantei-Conan-Majutsushi-no-Chousenjou) | 名探偵コナン 魔術師の挑戦状! | mono | 1999 | **Hidden features ×1** |
| [Meitantei Conan: Nishi no Meitantei Saidai no Kiki!?](Meitantei-Conan-Nishi-no-Meitantei-Saidai-no-Kiki) | 名探偵コナン 西の名探偵 最大の危機!? | mono | 2000 | **Hidden features ×1** · **Save file + format** · **Link play (trade)** |
| [Meitantei Conan: Yuugure no Oujo](Meitantei-Conan-Yuugure-no-Oujo) | 名探偵コナン 夕暮れの皇女 | Color | 2001 | **Hidden features ×1** · **Save file + format** · **Link play (copy)** |
| [Memories Off Festa](Memories-Off-Festa) | Memories Off Festa | Color | 2001 | **Save file + format** |
| [Metakomi Therapy: Nee Kiite!](Metakomi-Therapy-Nee-Kiite) | メタコミセラピー ねぇ聞いて! | mono | 2000 | **Debug menus ×2** · **Save file + format** · **Link play (trade)** |
| [Mikeneko Holmes: Ghost Panic](Mikeneko-Holmes-Ghost-Panic) | 三毛猫ホームズ ゴーストパニック | Color | 2001 | **Debug menus ×1** |
| [Mingle Magnet](Mingle-Magnet) | ミングルマグネット | mono | 1999 | **Link play (versus)** |
| [Mobile Suit Gundam MSVS](Mobile-Suit-Gundam-MSVS) | Mobile Suit GUNDAM MSVS | mono | 1999 | **Debug menus ×3** · **Hidden features ×1** · **Save file + format** · **Link play (versus)** |
| [Mobile WonderGate](Mobile-WonderGate) | モバイルワンダーゲート | mono | 2000 | **Save file + format** · **Online (WonderGate)** |
| [Moero!! Pro Yakyuu Rookies](Moero-Pro-Yakyuu-Rookies) | 燃えろ!!プロ野球 ルーキーズ | mono | 2000 | **Save file + format** · **Link play (versus)** |
| [Morita Shougi for WonderSwan](Morita-Shougi-for-WonderSwan) | 森田将棋 for ワンダースワン | mono | 1999 | **Save notes** |
| [Mr. Driller](Mr-Driller) | ミスタードリラー | Color | 2001 | **Hidden features ×1** · **Save notes** |

### N

| Game | Japanese title | System | Released | What's here |
|---|---|---|---|---|
| [Namco Super Wars](Namco-Super-Wars) | ナムコスーパーウォーズ | Color | 2002 | **Save notes** |
| [Naruto: Konoha Ninpouchou](Naruto-Konoha-Ninpouchou) | NARUTO -ナルト- 木ノ葉忍法帖 | Color | 2003 | technical notes |
| [Nazo-Ou Pocket](Nazo-Ou-Pocket) | 謎王pocket | mono | 1999 | **Save file + format** |
| [Neon Genesis Evangelion: Shito Ikusei](Neon-Genesis-Evangelion-Shito-Ikusei) | 新世紀エヴァンゲリオン シト育成 | mono | 1999 | **Debug menus ×1** · **Save file + format** |
| [Nice On](Nice-On) | ナイスオン | mono | 1999 | **Link play (versus)** |
| [Nihon Pro Mahjong Renmei Kounin: Tetsuman](Nihon-Pro-Mahjong-Renmei-Kounin-Tetsuman) | 日本プロ麻雀連盟公認 徹萬 | mono | 1999 | **Save file + format** · **Link play (versus)** |
| [Nobunaga no Yabou for WonderSwan](Nobunaga-no-Yabou-for-WonderSwan) | 信長の野望 for ワンダースワン | mono | 1999 | **Debug menus ×1** · **Link play (versus)** |

### O

| Game | Japanese title | System | Released | What's here |
|---|---|---|---|---|
| [O-chan no Oekaki Logic](O-chan-no-Oekaki-Logic) | おーちゃんのお絵かきロジック | mono | 2000 | **Save file + format** |
| [One Piece: Chopper no Daibouken](One-Piece-Chopper-no-Daibouken) | From TV animation ONE PIECE チョッパーの大冒険 | Color | 2003 | **Debug menus ×1** · **Save file + format** |
| [One Piece: Grand Battle Swan Colosseum](One-Piece-Grand-Battle-Swan-Colosseum) | From TV animation ONE PIECE グランドバトル 〜スワンコロシアム〜 | Color | 2002 | **Debug menus ×3** · **Link play (versus)** |
| [One Piece: Mezase Kaizoku Ou!](One-Piece-Mezase-Kaizoku-Ou) | From TV animation ONE PIECE 〜めざせ海賊王!〜 | mono | 2000 | **Debug menus ×1** · **Link play (copy)** |
| [One Piece: Niji no Shima Densetsu](One-Piece-Niji-no-Shima-Densetsu) | From TV animation ONE PIECE 〜虹の島伝説〜 | Color | 2001 | **Debug menus ×3** · **Save file + format** |
| [One Piece: Treasure Wars](One-Piece-Treasure-Wars) | From TV animation ONE PIECE トレジャーウォーズ | Color | 2002 | **Save file + format** · **Link play (versus)** |
| [One Piece: Treasure Wars 2: Buggy Land e Youkoso](One-Piece-Treasure-Wars-2-Buggy-Land-e-Youkoso) | From TV animation ONE PIECE トレジャーウォーズ2 バギーランドへようこそ | Color | 2002 | **Debug menus ×1** · **Save file + format** · **Link play (trade)** |

### P

| Game | Japanese title | System | Released | What's here |
|---|---|---|---|---|
| [Pocket Fighter](Pocket-Fighter) | ポケットファイター | mono | 2000 | **Debug menus ×4** · **Password entry** · **Online (WonderGate)** · **Link play (versus)** |
| [Pocket no Naka no Doraemon](Pocket-no-Naka-no-Doraemon) | ポケットの中のDoraemon | Color | 2001 | **Save file + format** |
| [Pro Mahjong Kiwame for WonderSwan](Pro-Mahjong-Kiwame-for-WonderSwan) | プロ麻雀 極 for ワンダースワン | mono | 1999 | **Save file + format** |
| [Puyo Puyo Tsuu](Puyo-Puyo-Tsuu) | ぷよぷよ通 | mono | 1999 | **Debug menus ×3** · **Link play (versus)** |
| [Puzzle Bobble](Puzzle-Bobble) | パズルボブル | mono | 1999 | **Debug menus ×3** · **Link play (versus)** |

### R

| Game | Japanese title | System | Released | What's here |
|---|---|---|---|---|
| [Rainbow Islands: Putty's Party](Rainbow-Islands-Puttys-Party) | レインボーアイランド 〜パティーズ☆パーティ〜 | mono | 2000 | **Online (WonderGate)** |
| [Raku Jongg](Raku-Jongg) | 落雀 | Color | 2001 | **Online (WonderGate)** · **Link play (versus)** |
| [Rhyme Rider Kerorican](Rhyme-Rider-Kerorican) | ライムライダー・ケロリカン | Color | 2000 | technical notes |
| [Ring Infinity](Ring-Infinity) | リング∞ | mono | 2000 | **Save file + format** · **Online (WonderGate)** |
| [Riviera: The Promised Land](Riviera-The-Promised-Land) | Riviera 〜約束の地リヴィエラ〜 | Color | 2002 | **Save file + format** |
| [Robot Works](Robot-Works) | ロボットワークス | mono | 2000 (uncertain) | **Password entry** · **Save file + format** |
| [Rockman & Forte: Mirai kara no Chousensha](Rockman-and-Forte-Mirai-kara-no-Chousensha) | ロックマン&フォルテ 未来からの挑戦者 | mono | 1999 (uncertain) | technical notes |
| [Rockman EXE N1 Battle](Rockman-EXE-N1-Battle) | ロックマンエグゼ N1バトル | Color | 2003 | **Save file + format** |
| [Rockman EXE WS](Rockman-EXE-WS) | ロックマンエグゼ WS | Color | 2003 | **Debug menus ×4** |
| [Romancing SaGa](Romancing-SaGa) | ロマンシング サ・ガ | Color | 2001 | **Save file + format** · **Asset map** |
| [Run=Dim: Return to Earth](Run-Dim-Return-to-Earth) | RUN＝DIM －Return of Earth－ | Color | 2002 | technical notes |

### S

| Game | Japanese title | System | Released | What's here |
|---|---|---|---|---|
| [Saint Seiya: Ougon Densetsu Hen Perfect Edition](Saint-Seiya-Ougon-Densetsu-Hen-Perfect-Edition) | 聖闘士星矢 黄金伝説編 Perfect Edition | Color | 2003 | technical notes |
| [Sangokushi for WonderSwan](Sangokushi-for-WonderSwan) | 三國志 for ワンダースワン | mono | 1999 | **Save file + format** · **Link play (versus)** |
| [Sangokushi II for WonderSwan](Sangokushi-II-for-WonderSwan) | 三國志II for ワンダースワン | mono | 2000 | **Save file + format** |
| [SD Gundam Eiyuuden: Kishi Densetsu](SD-Gundam-Eiyuuden-Kishi-Densetsu) | SDガンダム英雄伝 騎士伝説 | Color | 2001 | **Password entry** · **Save file + format** |
| [SD Gundam Eiyuuden: Musha Densetsu](SD-Gundam-Eiyuuden-Musha-Densetsu) | SDガンダム英雄伝 武者伝説 | Color | 2001 | **Debug menus ×1** · **Save file + format** |
| [SD Gundam G Generation: Gather Beat](SD-Gundam-G-Generation-Gather-Beat) | SDガンダム Gジェネレーション ギャザービート | mono | 2000 | **Debug menus ×1** · **Save file + format** · **Online (WonderGate)** |
| [SD Gundam G Generation: Gather Beat 2](SD-Gundam-G-Generation-Gather-Beat-2) | SDガンダム Gジェネレーション ギャザービート2 | Color | 2001 | **Save file + format** · **Online (WonderGate)** |
| [SD Gundam G Generation: Mono-Eye Gundams](SD-Gundam-G-Generation-Mono-Eye-Gundams) | SDガンダム Gジェネレーション モノアイガンダムズ | Color | 2002 | **Save file + format** |
| [SD Gundam Gashapon Senki: Episode One](SD-Gundam-Gashapon-Senki-Episode-One) | SDガンダム ガシャポン戦記 Episode One | mono | 1999 | **Online (WonderGate)** |
| [SD Gundam: Emotional Jam](SD-Gundam-Emotional-Jam) | SDガンダム エモーショナルジャム | mono | 1999 | **Debug menus ×5** · **Save file + format** |
| [SD Gundam: Operation U.C.](SD-Gundam-Operation-U-C) | SDガンダム オペレーションU.C. | Color | 2002 | **Hidden features ×1** · **Save file + format** · **Link play (versus)** |
| [Senkaiden Ni: TV Animation Senkaiden Houshin Engi Yori](Senkaiden-Ni-TV-Animation-Senkaiden-Houshin-Engi-Yori) | 仙界伝 弐 〜TVアニメーション仙界伝封神演義より〜 | Color | 2000 | **Passwords ×1** · **Save file + format** · **Link play (versus)** |
| [Senkaiden: TV Animation Senkaiden Houshin Engi Yori](Senkaiden-TV-Animation-Senkaiden-Houshin-Engi-Yori) | 仙界伝 〜TVアニメーション仙界伝封神演義より〜 | mono | 2000 | **Link play (versus)** |
| [Sennou Millennium](Sennou-Millennium) | 線脳 MILLENNIUM | mono | 2000 | **Save file + format** · **Online (WonderGate)** |
| [Shaman King: Asu e no Ishi](Shaman-King-Asu-e-no-Ishi) | シャーマンキング 未来への意志 | Color | 2002 | **Debug menus ×1** · **Save file + format** · **Link play (trade)** |
| [Shanghai Pocket](Shanghai-Pocket) | 上海Pocket | mono | 1999 | **Debug menus ×2** · **Save file + format** |
| [Shin Nihon Pro Wrestling: Toukon Retsuden](Shin-Nihon-Pro-Wrestling-Toukon-Retsuden) | 新日本プロレスリング闘魂烈伝 | mono | 1999 | **Debug menus ×1** |
| [Shougi Touryuumon](Shougi-Touryuumon) | 将棋登龍門 | mono | 1999 (uncertain) | **Debug menus ×2** · **Save file + format** · **Link play (versus)** |
| [Side Pocket for WonderSwan](Side-Pocket-for-WonderSwan) | サイドポケット for ワンダースワン | mono | 1999 | **Debug menus ×1** |
| [Slither Link](Slither-Link) | スリザーリンク | mono | 2000 | technical notes |
| [Soccer Yarou!: Challenge the World](Soccer-Yarou-Challenge-the-World) | サッカーやろう! 〜Challenge The World〜 | mono | 1999 | technical notes |
| [Sorobang](Sorobang) | そろばんぐ | Color | 2000 | **Save file + format** · **Link play (versus)** |
| [Sotsugyou for WonderSwan](Sotsugyou-for-WonderSwan) | 卒業 〜Graduation〜 for ワンダースワン | mono | 1999 | **Save file + format** |
| [Space Invaders](Space-Invaders) | スペースインベーダー | mono | 1999 | **Hidden features ×2** · **Link play (versus)** |
| [Star Hearts: Hoshi to Daichi no Shisha](Star-Hearts-Hoshi-to-Daichi-no-Shisha) | スターハーツ 〜星と大地の使者〜 | Color | 2001 | **Passwords ×1** · **Online (WonderGate)** · **Link play (versus)** |
| [Super Robot Taisen Compact](Super-Robot-Taisen-Compact) | スーパーロボット大戦COMPACT | mono | 1999 | **Debug menus ×1** · **Save file + format** |
| [Super Robot Taisen Compact 2 Dai-1-bu: Chijou Gekidou Hen](Super-Robot-Taisen-Compact-2-Dai-1-bu-Chijou-Gekidou-Hen) | スーパーロボット大戦COMPACT2 第1部:地上激動編 | mono | 2000 | **Debug menus ×1** · **Save file + format** |
| [Super Robot Taisen Compact 2 Dai-2-bu: Uchuu Gekishin Hen](Super-Robot-Taisen-Compact-2-Dai-2-bu-Uchuu-Gekishin-Hen) | スーパーロボット大戦COMPACT2 第2部:宇宙激震編 | mono | 2000 | **Debug menus ×1** · **Save file + format** |
| [Super Robot Taisen Compact 2 Dai-3-bu: Ginga Kessen Hen](Super-Robot-Taisen-Compact-2-Dai-3-bu-Ginga-Kessen-Hen) | スーパーロボット大戦COMPACT2 第3部:銀河決戦編 | mono | 2001 | **Save file + format** |
| [Super Robot Taisen Compact 3](Super-Robot-Taisen-Compact-3) | スーパーロボット大戦COMPACT3 | Color | 2003 | **Save file + format** |
| [Super Robot Taisen Compact for WonderSwan Color](Super-Robot-Taisen-Compact-for-WonderSwan-Color) | スーパーロボット大戦COMPACT for WonderSwanColor | Color | 2001 | **Save file + format** |

### T

| Game | Japanese title | System | Released | What's here |
|---|---|---|---|---|
| [Taikyoku Igo: Heisei Kiin](Taikyoku-Igo-Heisei-Kiin) | 対局囲碁 平成棋院 | mono | 2000 | **Debug menus ×1** · **Save file + format** · **Link play (versus)** |
| [Tanjou Debut for WonderSwan](Tanjou-Debut-for-WonderSwan) | 誕生 〜Debut〜 for ワンダースワン | mono | 2000 | technical notes |
| [Tare Panda no Gunpey](Tare-Panda-no-Gunpey) | たれぱんだのぐんぺい | mono | 1999 | **Debug menus ×4** · **Online (WonderGate)** · **Link play (versus)** |
| [Tekken Card Challenge](Tekken-Card-Challenge) | 鉄拳 カードチャレンジ | mono | 1999 | **Save file + format** · **Link play (versus)** |
| [Tenori-on](Tenori-on) | TENORI-ON | mono | release date unknown | **Save file + format** · **Homebrew / exhibition release** |
| [Terrors](Terrors) | TERRORS | mono | 1999 | **Save file + format** |
| [Terrors 2](Terrors-2) | TERRORS2 | Color | 2000 | **Save file + format** · **Online (WonderGate)** |
| [Tetris](Tetris) | テトリス | Color | 2002 | **Save file + format** · **Link play (versus)** |
| [Tetsujin 28-gou](Tetsujin-28-gou) | 鉄人28号 | mono | 1999 | technical notes |
| [Time Bokan Series: Bokan Densetsu: Buta mo Odaterya Doronboo](Time-Bokan-Series-Bokan-Densetsu-Buta-mo-Odaterya-Doronboo) | ボカン伝説 ブタもおだてりゃドロンボー | mono | 2000 | **Save file + format** · **Link play (versus)** |
| [Tokyo Majin Gakuen: Fuju Houroku](Tokyo-Majin-Gakuen-Fuju-Houroku) | 東京魔人学園符咒封録 | mono | 2000 | **Debug menus ×1** · **Save file + format** · **Link play (versus)** |
| [Tonpuusou](Tonpuusou) | 東風荘 | Color | 2001 | **Online (WonderGate)** |
| [Trump Collection 2: Bottom-Up Teki Sekai Isshuu no Tabi](Trump-Collection-2-Bottom-Up-Teki-Sekai-Isshuu-no-Tabi) | トランプコレクション2 ボトムアップ的世界一周の旅 | mono | 2000 | **Save file + format** |
| [Trump Collection: Bottom-Up Teki Trump Seikatsu](Trump-Collection-Bottom-Up-Teki-Trump-Seikatsu) | トランプコレクション ボトムアップ的トランプ生活 | mono | 1999 | **Save notes** |
| [Turntablist: DJ Battle](Turntablist-DJ-Battle) | TURNTABLIST －DJバトル－ | mono | 1999 | technical notes |

### U

| Game | Japanese title | System | Released | What's here |
|---|---|---|---|---|
| [Uchuu Senkan Yamato](Uchuu-Senkan-Yamato) | 宇宙戦艦ヤマト | Color | 2001 | **Debug menus ×5** · **Password entry** · **Save file + format** · **Online (WonderGate)** |
| [Ultraman: Hikari no Kuni no Shisha](Ultraman-Hikari-no-Kuni-no-Shisha) | ウルトラマン 光の国の使者 | Color | 2001 | **Debug menus ×1** · **Save file + format** |
| [Umizuri ni Ikou!](Umizuri-ni-Ikou) | 海釣りに行こう! | mono | 1999 | **Debug menus ×2** · **Passwords ×7** · **Save file + format** |
| [Uzumaki: Denshi Kaiki Hen](Uzumaki-Denshi-Kaiki-Hen) | うずまき 〜電視怪奇篇〜 | mono | 2000 | **Debug menus ×1** · **Save file + format** |
| [Uzumaki: Noroi Simulation](Uzumaki-Noroi-Simulation) | うずまき 〜呪いシミュレーション〜 | mono | 2000 | **Debug menus ×2** · **Save file + format** |

### V

| Game | Japanese title | System | Released | What's here |
|---|---|---|---|---|
| [Vaitz Blade](Vaitz-Blade) | ヴァイツブレイド | mono | 1999 | **Debug menus ×1** · **Link play (trade)** |

### W

| Game | Japanese title | System | Released | What's here |
|---|---|---|---|---|
| [Wasabi Produce: Street Dancer](Wasabi-Produce-Street-Dancer) | wuz↑b?（ワサビ）プロデュース ストリートダンサー | mono | 2000 | **Save file + format** |
| [Wild Card](Wild-Card) | ワイルドカード | Color | 2001 | **Debug menus ×1** · **Save file + format** |
| [With You: Mitsumete Itai](With-You-Mitsumete-Itai) | With You 〜みつめていたい〜 | Color | 2001 | **Save file + format** |
| [Wizardry Scenario 1: Proving Grounds of the Mad Overlord](Wizardry-Scenario-1-Proving-Grounds-of-the-Mad-Overlord) | ウィザードリィ シナリオ1 狂王の試練場 | Color | 2001 | **Save file + format** · **Online (WonderGate)** · **Link play (copy)** |
| [Wonder Classic](Wonder-Classic) | ナムコワンダークラシック | Color | 2001 | **Debug menus ×4** · **Online (WonderGate)** |
| [Wonder Stadium](Wonder-Stadium) | ワンダースタジアム | mono | 1999 | **Save notes** |
| [Wonder Stadium '99](Wonder-Stadium-99) | ワンダースタジアム'99 | mono | 1999 | **Link play (versus)** |
| [WonderSwan Handy Sonar](WonderSwan-Handy-Sonar) | ワンダースワンハンディーソナー | mono | 1999 | technical notes |

### X

| Game | Japanese title | System | Released | What's here |
|---|---|---|---|---|
| [X: Card of Fate](X-Card-of-Fate) | X CARD OF FATE | Color | 2002 | **Passwords ×258** · **Save file + format** · **Link play (versus)** |
| [XI [sai] Little](XI-sai-Little) | Xi［sai］Little | Color | 2001 | **Save file + format** · **Link play (versus)** |
