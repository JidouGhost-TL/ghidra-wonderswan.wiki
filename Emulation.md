# Emulation

The [extension's built-in emulator](Emulator) runs game code during analysis. These comparisons start each cartridge in that emulator and in Mesen 2 with scheduled START and A presses, then compare which code each runs in the first 1,500 frames. Matching code paths in this short sample do not establish that the game works throughout. Different paths may reflect timing, initial save contents or hardware details; the last column gives a possible cause when one was identified. These are diagnostic observations, not a compatibility rating.

## Method

- **Reference:** Mesen 2 at [commit b9fa69d](https://github.com/SourMesen/Mesen2/tree/b9fa69ddc6d0a331fb103fdb5eef6904305703c2), the recorded build used for these captures; no numbered release was recorded.
- **Duration:** 1,500 frames per cartridge version, from power-on.
- **Timing:** the ghidra-wonderswan emulator used instruction-budget timing, not its optional cycle-timed mode. Mesen 2 uses hardware timing. Instructions per frame were calibrated separately for each cartridge: the integer part of Mesen's recorded instruction count divided by 1,500, rather than either tool's default budget.
- **Input, with frame numbers starting at 0:** no buttons before frame 100. From frame 100, START is held when `frame % 40` is 0–2 and A when it is 20–22; all other buttons are released. Both sides use this schedule.
- **Comparison:** sets of unique executed CPU addresses, not identical instruction order, screen output or a full-game playthrough. Different banks can share a CPU address, so address overlap alone also does not prove identical banked code.

Of 204 compared versions, 26 had identical address sets and 178 had different sets. The README's former 99.4–99.96% figure described high address overlap in an earlier four-game test, not exact agreement across this table or across a whole game. Even 99.9% overlap leaves different paths. The README now points to these diagnostics instead of presenting that range as a general coverage claim.

| Game | Observation in the short sample | Possible cause of different paths |
|---|---|---|
| [Alchemist Marie & Elie: Futari no Atelier](Alchemist-Marie-and-Elie-Futari-no-Atelier) | The emulators took different code paths in this sample. | not identified |
| [Anchorz Field](Anchorz-Field) | The emulators took different code paths in this sample. | interrupt timing |
| [Another Heaven: Memory of Those Days](Another-Heaven-Memory-of-Those-Days) | The emulators took different code paths in this sample. | not identified |
| [Arc the Lad: Kishin Fukkatsu](Arc-the-Lad-Kishin-Fukkatsu) | The emulators took different code paths in this sample. | not identified |
| [Armored Unit](Armored-Unit) | The emulators took different code paths in this sample. | not identified |
| [Bakusou Dekotora Densetsu for WonderSwan](Bakusou-Dekotora-Densetsu-for-WonderSwan) | The emulators took different code paths in this sample. | interrupt timing |
| [Battle Spirit: Digimon Frontier](Battle-Spirit-Digimon-Frontier) | The emulators took different code paths in this sample. | not identified |
| [beatmania for WonderSwan](beatmania-for-WonderSwan) | The emulators took different code paths in this sample. | not identified |
| [Blue Wing Blitz](Blue-Wing-Blitz) | Both emulators ran the same code in this sample. | not identified |
| [Buffers Evolution](Buffers-Evolution) | The emulators took different code paths in this sample. | save-memory contents at power-on |
| [Cardcaptor Sakura: Sakura to Fushigi na Clow Card](Cardcaptor-Sakura-Sakura-to-Fushigi-na-Clow-Card) | The emulators took different code paths in this sample. | not identified |
| [Chaos Gear: Michibikareshi Mono](Chaos-Gear-Michibikareshi-Mono) | Both emulators ran the same code in this sample. | not identified |
| [Chocobo no Fushigi na Dungeon for WonderSwan](Chocobo-no-Fushigi-na-Dungeon-for-WonderSwan) | The emulators took different code paths in this sample. | not identified |
| [Chou Aniki: Otoko no Tamafuda](Chou-Aniki-Otoko-no-Tamafuda) | The emulators took different code paths in this sample. | not identified |
| [Chou Denki Card Battle: Youfu Makai](Chou-Denki-Card-Battle-Youfu-Makai) | The emulators took different code paths in this sample. Stopped early. | interrupt timing |
| [Clock Tower for WonderSwan](Clock-Tower-for-WonderSwan) | The emulators took different code paths in this sample. | not identified |
| [Crazy Climber](Crazy-Climber) | The emulators took different code paths in this sample. | interrupt timing |
| [D's Garage 21 Koubo Game: Tane o Maku Tori](Ds-Garage-21-Koubo-Game-Tane-o-Maku-Tori) | The emulators took different code paths in this sample. | not identified |
| [Dark Eyes: Battle Gate](Dark-Eyes-Battle-Gate) | The emulators took different code paths in this sample. | not identified |
| [Densha de Go!](Densha-de-Go) | The emulators took different code paths in this sample. | not identified |
| [Densha de Go! 2](Densha-de-Go-2) | The emulators took different code paths in this sample. Stopped early. | a hardware detail our emulator does not model yet |
| [Dicing Knight.](Dicing-Knight) | The emulators took different code paths in this sample. | not identified |
| [Digimon Adventure (Campaign Limited Version)](Digimon-Adventure-Campaign-Limited-Version) | Both emulators ran the same code in this sample. | not identified |
| [Digimon Adventure 02: D1 Tamers](Digimon-Adventure-02-D1-Tamers) | Both emulators ran the same code in this sample. | not identified |
| [Digimon Adventure 02: Tag Tamers](Digimon-Adventure-02-Tag-Tamers) | Both emulators ran the same code in this sample. | not identified |
| [Digimon Adventure: Anode Tamer](Digimon-Adventure-Anode-Tamer) | Both emulators ran the same code in this sample. | not identified |
| [Digimon Adventure: Cathode Tamer](Digimon-Adventure-Cathode-Tamer) | Both emulators ran the same code in this sample. | not identified |
| [Digimon Anode/Cathode Tamer: Veedramon Version](Digimon-Anode-Cathode-Tamer-Veedramon-Version) | Both emulators ran the same code in this sample. | not identified |
| [Digimon Tamers: Battle Spirit](Digimon-Tamers-Battle-Spirit) | The emulators took different code paths in this sample. | a hardware detail our emulator does not model yet |
| [Digimon Tamers: Battle Spirit Ver. 1.5](Digimon-Tamers-Battle-Spirit-Ver-1-5) | The emulators took different code paths in this sample. | a hardware detail our emulator does not model yet |
| [Digimon Tamers: Brave Tamer](Digimon-Tamers-Brave-Tamer) | Both emulators ran the same code in this sample. | not identified |
| [Digimon Tamers: Digimon Medley](Digimon-Tamers-Digimon-Medley) | The emulators took different code paths in this sample. | not identified |
| [Digimon Ver. WonderSwan](Digimon-Ver-WonderSwan) | Both emulators ran the same code in this sample. | not identified |
| [Digital Monster Card Game Ver. WonderSwan Color](Digital-Monster-Card-Game-Ver-WonderSwan-Color) | The emulators took different code paths in this sample. | not identified |
| [Digital Monster Ver. WonderSwan](Digital-Monster-Ver-WonderSwan) | Both emulators ran the same code in this sample. | not identified |
| [Digital Monster: D-Project](Digital-Monster-D-Project) | The emulators took different code paths in this sample. | not identified |
| [Digital Partner](Digital-Partner) | The emulators took different code paths in this sample. | not identified |
| [Dokodemo Hamster](Dokodemo-Hamster) | The emulators took different code paths in this sample. | not identified |
| [Dokodemo Hamster 3](Dokodemo-Hamster-3) | The emulators took different code paths in this sample. | not identified |
| [Dragon Ball](Dragon-Ball) | The emulators took different code paths in this sample. | a hardware detail our emulator does not model yet |
| [Engacho! for WonderSwan](Engacho-for-WonderSwan) | The emulators took different code paths in this sample. | not identified |
| [Fever: Sankyo Koushiki Pachinko Simulation for WonderSwan](Fever-Sankyo-Koushiki-Pachinko-Simulation-for-WonderSwan) | The emulators took different code paths in this sample. | not identified |
| [Final Fantasy](Final-Fantasy) | The emulators took different code paths in this sample. | not identified |
| [Final Fantasy II](Final-Fantasy-II) | The emulators took different code paths in this sample. | not identified |
| [Final Fantasy IV](Final-Fantasy-IV) | Both emulators ran the same code in this sample. | not identified |
| [Final Lap 2000](Final-Lap-2000) | The emulators took different code paths in this sample. | not identified |
| [Final Lap Special](Final-Lap-Special) | The emulators took different code paths in this sample. | not identified |
| [Fire Pro Wrestling for WonderSwan](Fire-Pro-Wrestling-for-WonderSwan) | The emulators took different code paths in this sample. Stopped early. | interrupt timing |
| [Fishing Freaks: Bass Rise for WonderSwan](Fishing-Freaks-Bass-Rise-for-WonderSwan) | Both emulators ran the same code in this sample. | not identified |
| [Flash Koibito-kun](Flash-Koibito-kun) | The emulators took different code paths in this sample. | save-memory contents at power-on |
| [Front Mission](Front-Mission) | The emulators took different code paths in this sample. | interrupt timing |
| [Ganso Jajamaru-kun](Ganso-Jajamaru-kun) | The emulators took different code paths in this sample. | timing |
| [Gekitou! Crush Gear Turbo: Gear Champion League](Gekitou-Crush-Gear-Turbo-Gear-Champion-League) | The emulators took different code paths in this sample. | interrupt timing |
| [Gensoumaden Saiyuki Retribution: Hi no Ataru Basho de](Gensoumaden-Saiyuki-Retribution-Hi-no-Ataru-Basho-de) | The emulators took different code paths in this sample. | not identified |
| [Glocal Hexcite](Glocal-Hexcite) | The emulators took different code paths in this sample. | not identified |
| [Golden Axe](Golden-Axe) | The emulators took different code paths in this sample. | not identified |
| [Gomoku Narabe & Reversi Touryuumon](Gomoku-Narabe-and-Reversi-Touryuumon) | Both emulators ran the same code in this sample. | not identified |
| [Gorakuou Tango!](Gorakuou-Tango) | The emulators took different code paths in this sample. | timing |
| [Gransta Chronicle](Gransta-Chronicle) | The emulators took different code paths in this sample. | not identified |
| [Guilty Gear Petit](Guilty-Gear-Petit) | The emulators took different code paths in this sample. | interrupt timing |
| [Guilty Gear Petit 2](Guilty-Gear-Petit-2) | The emulators took different code paths in this sample. | interrupt timing |
| [Gunpey](Gunpey) | The emulators took different code paths in this sample. | timing |
| [Gunpey EX](Gunpey-EX) | The emulators took different code paths in this sample. | not identified |
| [Hanafuda Shiyouyo](Hanafuda-Shiyouyo) | Both emulators ran the same code in this sample. | not identified |
| [Hanjuku Hero: Aa, Sekai yo Hanjuku Nare...!!](Hanjuku-Hero-Aa-Sekai-yo-Hanjuku-Nare) | The emulators took different code paths in this sample. | not identified |
| [Harobots](Harobots) | The emulators took different code paths in this sample. | timing |
| [Hataraku Chocobo](Hataraku-Chocobo) | Both emulators ran the same code in this sample. | not identified |
| [Hunter × Hunter: Greed Island](Hunter-x-Hunter-Greed-Island) | The emulators took different code paths in this sample. | not identified |
| [Hunter × Hunter: Ishi o Tsugu Mono](Hunter-x-Hunter-Ishi-o-Tsugu-Mono) | The emulators took different code paths in this sample. | not identified |
| [Hunter × Hunter: Michibikareshi Mono](Hunter-x-Hunter-Michibikareshi-Mono) | The emulators took different code paths in this sample. | not identified |
| [Hunter × Hunter: Sorezore no Ketsui](Hunter-x-Hunter-Sorezore-no-Ketsui) | The emulators took different code paths in this sample. | not identified |
| [Inuyasha: Fuuun Emaki](Inuyasha-Fuuun-Emaki) | The emulators took different code paths in this sample. | interrupt timing |
| [Inuyasha: Kagome no Sengoku Nikki](Inuyasha-Kagome-no-Sengoku-Nikki) | The emulators took different code paths in this sample. | interrupt timing |
| [Inuyasha: Kagome no Yume Nikki](Inuyasha-Kagome-no-Yume-Nikki) | The emulators took different code paths in this sample. | save-memory contents at power-on |
| [Judgement Silversword: Rebirth Edition](Judgement-Silversword-Rebirth-Edition) | The emulators took different code paths in this sample. | not identified |
| [Kakutou Ryouri Densetsu Bistro Recipe: Wonder Battle Hen](Kakutou-Ryouri-Densetsu-Bistro-Recipe-Wonder-Battle-Hen) | Both emulators ran the same code in this sample. | not identified |
| [Kaze no Klonoa: Moonlight Museum](Kaze-no-Klonoa-Moonlight-Museum) | The emulators took different code paths in this sample. | interrupt timing |
| [Keiba Yosou Shien Soft: Yosou Shinkaron](Keiba-Yosou-Shien-Soft-Yosou-Shinkaron) | Both emulators ran the same code in this sample. | not identified |
| [Kidou Senshi Gundam SEED](Kidou-Senshi-Gundam-SEED) | The emulators took different code paths in this sample. | timing |
| [Kidou Senshi Gundam Vol. 1: Side 7](Kidou-Senshi-Gundam-Vol-1-Side-7) | The emulators took different code paths in this sample. | not identified |
| [Kidou Senshi Gundam Vol. 2: Jaburo](Kidou-Senshi-Gundam-Vol-2-Jaburo) | Both emulators ran the same code in this sample. | not identified |
| [Kidou Senshi Gundam Vol. 3: A Baoa Qu](Kidou-Senshi-Gundam-Vol-3-A-Baoa-Qu) | The emulators took different code paths in this sample. | not identified |
| [Kidou Senshi Gundam: Giren no Yabou Tokubetsu Hen: Aoki Hoshi no Hasha](Kidou-Senshi-Gundam-Giren-no-Yabou-Tokubetsu-Hen-Aoki-Hoshi-no-Hasha) | The emulators took different code paths in this sample. | interrupt timing |
| [Kinnikuman Nisei: Choujin Seisenshi](Kinnikuman-Nisei-Choujin-Seisenshi) | The emulators took different code paths in this sample. | a hardware detail our emulator does not model yet |
| [Kinnikuman Nisei: Dream Tag Match](Kinnikuman-Nisei-Dream-Tag-Match) | The emulators took different code paths in this sample. | a hardware detail our emulator does not model yet |
| [Kiss yori...: Seaside Serenade](Kiss-yori-Seaside-Serenade) | The emulators took different code paths in this sample. | not identified |
| [Kosodate Quiz: Dokodemo My Angel](Kosodate-Quiz-Dokodemo-My-Angel) | The emulators took different code paths in this sample. | not identified |
| [Kurupara](Kurupara) | The emulators took different code paths in this sample. | not identified |
| [Kyousouba Ikusei Simulation: Keiba](Kyousouba-Ikusei-Simulation-Keiba) | The emulators took different code paths in this sample. | not identified |
| [Langrisser Millennium WS: The Last Century](Langrisser-Millennium-WS-The-Last-Century) | The emulators took different code paths in this sample. | not identified |
| [Last Alive](Last-Alive) | The emulators took different code paths in this sample. | not identified |
| [Last Stand](Last-Stand) | The emulators took different code paths in this sample. | not identified |
| [Lode Runner for WonderSwan](Lode-Runner-for-WonderSwan) | The emulators took different code paths in this sample. | not identified |
| [Macross: True Love Song](Macross-True-Love-Song) | The emulators took different code paths in this sample. | not identified |
| [Magical Drop for WonderSwan](Magical-Drop-for-WonderSwan) | Both emulators ran the same code in this sample. | not identified |
| [Mahjong Touryuumon](Mahjong-Touryuumon) | The emulators took different code paths in this sample. | not identified |
| [Makai Toushi SaGa](Makai-Toushi-SaGa) | The emulators took different code paths in this sample. | not identified |
| [Makaimura for WonderSwan](Makaimura-for-WonderSwan) | The emulators took different code paths in this sample. | not identified |
| [Medarot Perfect Edition: Kabuto Version](Medarot-Perfect-Edition-Kabuto-Version) | The emulators took different code paths in this sample. | not identified |
| [Medarot Perfect Edition: Kuwagata Version](Medarot-Perfect-Edition-Kuwagata-Version) | The emulators took different code paths in this sample. | not identified |
| [Meitantei Conan: Majutsushi no Chousenjou!](Meitantei-Conan-Majutsushi-no-Chousenjou) | The emulators took different code paths in this sample. | not identified |
| [Meitantei Conan: Nishi no Meitantei Saidai no Kiki!?](Meitantei-Conan-Nishi-no-Meitantei-Saidai-no-Kiki) | The emulators took different code paths in this sample. Stopped early. | ROM bank switching |
| [Meitantei Conan: Yuugure no Oujo](Meitantei-Conan-Yuugure-no-Oujo) | The emulators took different code paths in this sample. | not identified |
| [Memories Off Festa](Memories-Off-Festa) | The emulators took different code paths in this sample. | not identified |
| [Metakomi Therapy: Nee Kiite!](Metakomi-Therapy-Nee-Kiite) | Both emulators ran the same code in this sample. | not identified |
| [Mikeneko Holmes: Ghost Panic](Mikeneko-Holmes-Ghost-Panic) | The emulators took different code paths in this sample. | a hardware detail our emulator does not model yet |
| [Mingle Magnet](Mingle-Magnet) | The emulators took different code paths in this sample. | not identified |
| [Mobile Suit Gundam MSVS](Mobile-Suit-Gundam-MSVS) | Both emulators ran the same code in this sample. | not identified |
| [Mobile WonderGate](Mobile-WonderGate) | The emulators took different code paths in this sample. Stopped early. | an instruction our emulator could not decode |
| [Moero!! Pro Yakyuu Rookies](Moero-Pro-Yakyuu-Rookies) | The emulators took different code paths in this sample. Stopped early. | interrupt timing |
| [Morita Shougi for WonderSwan](Morita-Shougi-for-WonderSwan) | The emulators took different code paths in this sample. | a hardware detail our emulator does not model yet |
| [Mr. Driller](Mr-Driller) | The emulators took different code paths in this sample. | not identified |
| [Namco Super Wars](Namco-Super-Wars) | The emulators took different code paths in this sample. | a hardware detail our emulator does not model yet |
| [Naruto: Konoha Ninpouchou](Naruto-Konoha-Ninpouchou) | The emulators took different code paths in this sample. | not identified |
| [Nazo-Ou Pocket](Nazo-Ou-Pocket) | The emulators took different code paths in this sample. | not identified |
| [Neon Genesis Evangelion: Shito Ikusei](Neon-Genesis-Evangelion-Shito-Ikusei) | The emulators took different code paths in this sample. | not identified |
| [Nice On](Nice-On) | The emulators took different code paths in this sample. | not identified |
| [Nihon Pro Mahjong Renmei Kounin: Tetsuman](Nihon-Pro-Mahjong-Renmei-Kounin-Tetsuman) | The emulators took different code paths in this sample. | interrupt timing |
| [Nobunaga no Yabou for WonderSwan](Nobunaga-no-Yabou-for-WonderSwan) | The emulators took different code paths in this sample. | a hardware detail our emulator does not model yet |
| [O-chan no Oekaki Logic](O-chan-no-Oekaki-Logic) | The emulators took different code paths in this sample. | not identified |
| [One Piece: Chopper no Daibouken](One-Piece-Chopper-no-Daibouken) | The emulators took different code paths in this sample. | not identified |
| [One Piece: Grand Battle Swan Colosseum](One-Piece-Grand-Battle-Swan-Colosseum) | The emulators took different code paths in this sample. | not identified |
| [One Piece: Mezase Kaizoku Ou!](One-Piece-Mezase-Kaizoku-Ou) | The emulators took different code paths in this sample. | not identified |
| [One Piece: Niji no Shima Densetsu](One-Piece-Niji-no-Shima-Densetsu) | The emulators took different code paths in this sample. | timing |
| [One Piece: Treasure Wars](One-Piece-Treasure-Wars) | The emulators took different code paths in this sample. | a hardware detail our emulator does not model yet |
| [One Piece: Treasure Wars 2: Buggy Land e Youkoso](One-Piece-Treasure-Wars-2-Buggy-Land-e-Youkoso) | The emulators took different code paths in this sample. | not identified |
| [Pocket Fighter](Pocket-Fighter) | The emulators took different code paths in this sample. | not identified |
| [Pocket no Naka no Doraemon](Pocket-no-Naka-no-Doraemon) | The emulators took different code paths in this sample. | not identified |
| [Pro Mahjong Kiwame for WonderSwan](Pro-Mahjong-Kiwame-for-WonderSwan) | The emulators took different code paths in this sample. | not identified |
| [Puyo Puyo Tsuu](Puyo-Puyo-Tsuu) | The emulators took different code paths in this sample. | not identified |
| [Puzzle Bobble](Puzzle-Bobble) | The emulators took different code paths in this sample. | save-memory contents at power-on |
| [Rainbow Islands: Putty's Party](Rainbow-Islands-Puttys-Party) | The emulators took different code paths in this sample. | not identified |
| [Raku Jongg](Raku-Jongg) | Both emulators ran the same code in this sample. | not identified |
| [Rhyme Rider Kerorican](Rhyme-Rider-Kerorican) | The emulators took different code paths in this sample. | timing |
| [Ring Infinity](Ring-Infinity) | The emulators took different code paths in this sample. | not identified |
| [Riviera: The Promised Land](Riviera-The-Promised-Land) | Both emulators ran the same code in this sample. | not identified |
| [Robot Works](Robot-Works) | The emulators took different code paths in this sample. | not identified |
| [Rockman & Forte: Mirai kara no Chousensha](Rockman-and-Forte-Mirai-kara-no-Chousensha) | The emulators took different code paths in this sample. | not identified |
| [Rockman EXE N1 Battle](Rockman-EXE-N1-Battle) | The emulators took different code paths in this sample. | not identified |
| [Rockman EXE WS](Rockman-EXE-WS) | The emulators took different code paths in this sample. | timing |
| [Romancing SaGa](Romancing-SaGa) | The emulators took different code paths in this sample. | not identified |
| [Run=Dim: Return to Earth](Run-Dim-Return-to-Earth) | The emulators took different code paths in this sample. | DMA timing |
| [Saint Seiya: Ougon Densetsu Hen Perfect Edition](Saint-Seiya-Ougon-Densetsu-Hen-Perfect-Edition) | The emulators took different code paths in this sample. | timing |
| [Sangokushi for WonderSwan](Sangokushi-for-WonderSwan) | The emulators took different code paths in this sample. | a hardware detail our emulator does not model yet |
| [Sangokushi II for WonderSwan](Sangokushi-II-for-WonderSwan) | The emulators took different code paths in this sample. | interrupt timing |
| [SD Gundam Eiyuuden: Kishi Densetsu](SD-Gundam-Eiyuuden-Kishi-Densetsu) | The emulators took different code paths in this sample. | timing |
| [SD Gundam Eiyuuden: Musha Densetsu](SD-Gundam-Eiyuuden-Musha-Densetsu) | The emulators took different code paths in this sample. | timing |
| [SD Gundam G Generation: Gather Beat](SD-Gundam-G-Generation-Gather-Beat) | The emulators took different code paths in this sample. | not identified |
| [SD Gundam G Generation: Gather Beat 2](SD-Gundam-G-Generation-Gather-Beat-2) | The emulators took different code paths in this sample. | not identified |
| [SD Gundam G Generation: Mono-Eye Gundams](SD-Gundam-G-Generation-Mono-Eye-Gundams) | The emulators took different code paths in this sample. | interrupt timing |
| [SD Gundam Gashapon Senki: Episode One](SD-Gundam-Gashapon-Senki-Episode-One) | The emulators took different code paths in this sample. | not identified |
| [SD Gundam: Emotional Jam](SD-Gundam-Emotional-Jam) | The emulators took different code paths in this sample. | not identified |
| [SD Gundam: Operation U.C.](SD-Gundam-Operation-U-C) | The emulators took different code paths in this sample. | not identified |
| [Senkaiden Ni: TV Animation Senkaiden Houshin Engi Yori](Senkaiden-Ni-TV-Animation-Senkaiden-Houshin-Engi-Yori) | The emulators took different code paths in this sample. | interrupt timing |
| [Senkaiden: TV Animation Senkaiden Houshin Engi Yori](Senkaiden-TV-Animation-Senkaiden-Houshin-Engi-Yori) | Both emulators ran the same code in this sample. | not identified |
| [Sennou Millennium](Sennou-Millennium) | The emulators took different code paths in this sample. | not identified |
| [Shaman King: Asu e no Ishi](Shaman-King-Asu-e-no-Ishi) | The emulators took different code paths in this sample. | not identified |
| [Shanghai Pocket](Shanghai-Pocket) | The emulators took different code paths in this sample. | timing |
| [Shin Nihon Pro Wrestling: Toukon Retsuden](Shin-Nihon-Pro-Wrestling-Toukon-Retsuden) | The emulators took different code paths in this sample. | timing |
| [Shougi Touryuumon](Shougi-Touryuumon) | The emulators took different code paths in this sample. | not identified |
| [Side Pocket for WonderSwan](Side-Pocket-for-WonderSwan) | The emulators took different code paths in this sample. | not identified |
| [Slither Link](Slither-Link) | The emulators took different code paths in this sample. | not identified |
| [Soccer Yarou!: Challenge the World](Soccer-Yarou-Challenge-the-World) | The emulators took different code paths in this sample. | not identified |
| [Sorobang](Sorobang) | The emulators took different code paths in this sample. | a hardware detail our emulator does not model yet |
| [Sotsugyou for WonderSwan](Sotsugyou-for-WonderSwan) | The emulators took different code paths in this sample. | not identified |
| [Space Invaders](Space-Invaders) | The emulators took different code paths in this sample. | not identified |
| [Star Hearts: Hoshi to Daichi no Shisha](Star-Hearts-Hoshi-to-Daichi-no-Shisha) | The emulators took different code paths in this sample. | not identified |
| [Super Robot Taisen Compact](Super-Robot-Taisen-Compact) | The emulators took different code paths in this sample. | timing |
| [Super Robot Taisen Compact 2 Dai-1-bu: Chijou Gekidou Hen](Super-Robot-Taisen-Compact-2-Dai-1-bu-Chijou-Gekidou-Hen) | The emulators took different code paths in this sample. | timing |
| [Super Robot Taisen Compact 2 Dai-2-bu: Uchuu Gekishin Hen](Super-Robot-Taisen-Compact-2-Dai-2-bu-Uchuu-Gekishin-Hen) | The emulators took different code paths in this sample. | timing |
| [Super Robot Taisen Compact 2 Dai-3-bu: Ginga Kessen Hen](Super-Robot-Taisen-Compact-2-Dai-3-bu-Ginga-Kessen-Hen) | The emulators took different code paths in this sample. | timing |
| [Super Robot Taisen Compact 3](Super-Robot-Taisen-Compact-3) | The emulators took different code paths in this sample. | a hardware detail our emulator does not model yet |
| [Super Robot Taisen Compact for WonderSwan Color](Super-Robot-Taisen-Compact-for-WonderSwan-Color) | The emulators took different code paths in this sample. | a hardware detail our emulator does not model yet |
| [Taikyoku Igo: Heisei Kiin](Taikyoku-Igo-Heisei-Kiin) | The emulators took different code paths in this sample. | not identified |
| [Tanjou Debut for WonderSwan](Tanjou-Debut-for-WonderSwan) | The emulators took different code paths in this sample. | not identified |
| [Tare Panda no Gunpey](Tare-Panda-no-Gunpey) | The emulators took different code paths in this sample. | not identified |
| [Tekken Card Challenge](Tekken-Card-Challenge) | The emulators took different code paths in this sample. | not identified |
| [Tenori-on](Tenori-on) | The emulators took different code paths in this sample. | not identified |
| [Terrors](Terrors) | The emulators took different code paths in this sample. | not identified |
| [Terrors 2](Terrors-2) | The emulators took different code paths in this sample. | a hardware detail our emulator does not model yet |
| [Tetris](Tetris) | The emulators took different code paths in this sample. | not identified |
| [Tetsujin 28-gou](Tetsujin-28-gou) | The emulators took different code paths in this sample. | not identified |
| [Time Bokan Series: Bokan Densetsu: Buta mo Odaterya Doronboo](Time-Bokan-Series-Bokan-Densetsu-Buta-mo-Odaterya-Doronboo) | Both emulators ran the same code in this sample. | not identified |
| [Tokyo Majin Gakuen: Fuju Houroku](Tokyo-Majin-Gakuen-Fuju-Houroku) | The emulators took different code paths in this sample. | not identified |
| [Tonpuusou](Tonpuusou) | The emulators took different code paths in this sample. | a hardware detail our emulator does not model yet |
| [Trump Collection 2: Bottom-Up Teki Sekai Isshuu no Tabi](Trump-Collection-2-Bottom-Up-Teki-Sekai-Isshuu-no-Tabi) | The emulators took different code paths in this sample. | not identified |
| [Trump Collection: Bottom-Up Teki Trump Seikatsu](Trump-Collection-Bottom-Up-Teki-Trump-Seikatsu) | The emulators took different code paths in this sample. | not identified |
| [Turntablist: DJ Battle](Turntablist-DJ-Battle) | The emulators took different code paths in this sample. | interrupt timing |
| [Uchuu Senkan Yamato](Uchuu-Senkan-Yamato) | The emulators took different code paths in this sample. | not identified |
| [Ultraman: Hikari no Kuni no Shisha](Ultraman-Hikari-no-Kuni-no-Shisha) | The emulators took different code paths in this sample. | interrupt timing |
| [Umizuri ni Ikou!](Umizuri-ni-Ikou) | The emulators took different code paths in this sample. | not identified |
| [Uzumaki: Denshi Kaiki Hen](Uzumaki-Denshi-Kaiki-Hen) | The emulators took different code paths in this sample. | not identified |
| [Uzumaki: Noroi Simulation](Uzumaki-Noroi-Simulation) | The emulators took different code paths in this sample. | not identified |
| [Vaitz Blade](Vaitz-Blade) | The emulators took different code paths in this sample. | not identified |
| [Wasabi Produce: Street Dancer](Wasabi-Produce-Street-Dancer) | The emulators took different code paths in this sample. | not identified |
| [Wild Card](Wild-Card) | The emulators took different code paths in this sample. | not identified |
| [With You: Mitsumete Itai](With-You-Mitsumete-Itai) | The emulators took different code paths in this sample. | not identified |
| [Wizardry Scenario 1: Proving Grounds of the Mad Overlord](Wizardry-Scenario-1-Proving-Grounds-of-the-Mad-Overlord) | The emulators took different code paths in this sample. | not identified |
| [Wonder Classic](Wonder-Classic) | The emulators took different code paths in this sample. | not identified |
| [Wonder Stadium](Wonder-Stadium) | The emulators took different code paths in this sample. | not identified |
| [Wonder Stadium '99](Wonder-Stadium-99) | The emulators took different code paths in this sample. | not identified |
| [WonderSwan Handy Sonar](WonderSwan-Handy-Sonar) | The emulators took different code paths in this sample. | not identified |
| [X: Card of Fate](X-Card-of-Fate) | The emulators took different code paths in this sample. | not identified |
| [XI [sai] Little](XI-sai-Little) | The emulators took different code paths in this sample. | a hardware detail our emulator does not model yet |
