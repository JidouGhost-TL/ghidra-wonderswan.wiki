# Inuyasha: Fuuun Emaki: save map

Part of [Inuyasha: Fuuun Emaki](Inuyasha-Fuuun-Emaki#save-data); all games: [Home](Home), [Save data](Save-Data).

Every field the game saves, with the address it lives at in RAM while you play (the save block is a copy of this RAM area; see the block list on the game's page), its size in bytes, a name and what it means. Names come from how the game's code uses the field; names marked *(guessed)* are inferred from the code that writes them. Addresses like `c000:4532` point to the game code that uses the field ([how to read addresses](Glossary#addresses-c0002837-0x0500-0x32078a)).

## Saved fields (125)

| RAM | Size | Name | Meaning | Written by (routines) |
|---|---|---|---|---|
| 0x10000-103ef | 1008 | sram_0000 | - | 2 |
| 0x10800-1086f | 112 | sram_0800 | - | 1 |
| 0x10c00-10c01 | 2 | sram_0c00 | - | 2 |
| 0x10c02-10c03 | 2 | sram_0c02 | - | 2 |
| 0x15000-15001 | 2 | sram_5000 | - | 1 |
| 0x15002-15003 | 2 | sram_5002 | - | 1 |
| 0x15004-15005 | 2 | sram_5004 | - | 1 |
| 0x15006-15007 | 2 | sram_5006 | - | 1 |
| 0x15008-15009 | 2 | sram_5008 | - | 1 |
| 0x1500a-1500b | 2 | sram_500a | - | 1 |
| 0x1500c-1500d | 2 | sram_500c | - | 1 |
| 0x1500e-1500f | 2 | sram_500e | - | 0 |
| 0x15010-1502d | 30 | sram_5010 | - | 0 |
| 0x1502e-1502f | 2 | sram_502e | - | 1 |
| 0x15030-15031 | 2 | sram_5030 | - | 1 |
| 0x15032-15033 | 2 | sram_5032 | - | 1 |
| 0x15034-15035 | 2 | sram_5034 | - | 1 |
| 0x15036-15037 | 2 | sram_5036 | - | 1 |
| 0x15038-1503b | 4 | sram_5038 | - | 0 |
| 0x15104-15105 | 2 | sram_5104 | - | 0 |
| 0x1510e-15123 | 22 | sram_510e | - | 0 |
| 0x15128-15129 | 2 | sram_5128 | - | 0 |
| 0x15132-15147 | 22 | sram_5132 | - | 0 |
| 0x1514c-1514d | 2 | sram_514c | - | 0 |
| 0x15156-1516b | 22 | sram_5156 | - | 0 |
| 0x15170-15171 | 2 | sram_5170 | - | 0 |
| 0x1517a-1518f | 22 | sram_517a | - | 0 |
| 0x15194-15195 | 2 | sram_5194 | - | 0 |
| 0x1519e-151b3 | 22 | sram_519e | - | 0 |
| 0x15280-1545f | 480 | sram_5280 | - | 1 |
| 0x15980-15981 | 2 | sram_5980 | - | 5 |
| 0x15982-15983 | 2 | sram_5982 | - | 1 |
| 0x15984-15985 | 2 | sram_5984 | - | 1 |
| 0x15986 | 1 | sram_5986 | - | 1 |
| 0x15987 | 1 | sram_5987 | - | 1 |
| 0x15988 | 1 | sram_5988 | - | 1 |
| 0x15989 | 1 | sram_5989 | - | 1 |
| 0x16000-16001 | 2 | sram_6000 | - | 1 |
| 0x16002-16003 | 2 | sram_6002 | - | 1 |
| 0x16004-16005 | 2 | sram_6004 | - | 2 |
| 0x16006-16007 | 2 | sram_6006 | - | 1 |
| 0x16008-16009 | 2 | sram_6008 | - | 1 |
| 0x1600a-1600b | 2 | sram_600a | - | 1 |
| 0x1600c-1600d | 2 | sram_600c | - | 1 |
| 0x1600e-1600f | 2 | sram_600e | - | 2 |
| 0x16010-16011 | 2 | sram_6010 | - | 2 |
| 0x16012-16013 | 2 | sram_6012 | - | 4 |
| 0x16014-16015 | 2 | sram_6014 | - | 4 |
| 0x16016-16017 | 2 | sram_6016 | - | 4 |
| 0x16018-16019 | 2 | sram_6018 | - | 4 |
| 0x1601a-1601b | 2 | sram_601a | - | 12 |
| 0x1601c-1601d | 2 | sram_601c | - | 2 |
| 0x1601e-1601f | 2 | sram_601e | - | 2 |
| 0x16020-16021 | 2 | sram_6020 | - | 2 |
| 0x16022-16023 | 2 | sram_6022 | - | 2 |
| 0x16024-1603d | 26 | sram_6024 | - | 7 |
| 0x1603e-1603f | 2 | sram_603e | - | 3 |
| 0x16040-16061 | 34 | sram_6040 | - | 11 |
| 0x16062-16063 | 2 | sram_6062 | - | 3 |
| 0x16064-16085 | 34 | sram_6064 | - | 11 |
| 0x16086-16087 | 2 | sram_6086 | - | 3 |
| 0x16088-160a9 | 34 | sram_6088 | - | 11 |
| 0x160aa-160ab | 2 | sram_60aa | - | 3 |
| 0x160ac-160b3 | 8 | sram_60ac | - | 4 |
| 0x160b4-160b5 | 2 | sram_60b4 | - | 3 |
| 0x160b6 | 1 | sram_60b6 | - | 12 |
| 0x160b7 | 1 | sram_60b7 | - | 1 |
| 0x160b8 | 1 | sram_60b8 | - | 11 |
| 0x160c4-160c5 | 2 | sram_60c4 | - | 3 |
| 0x160d7 | 1 | sram_60d7 | - | 3 |
| 0x16800-16801 | 2 | sram_6800 | - | 6 |
| 0x16802-16803 | 2 | sram_6802 | - | 5 |
| 0x16804-16805 | 2 | sram_6804 | - | 5 |
| 0x16806-16807 | 2 | sram_6806 | - | 2 |
| 0x16808-16809 | 2 | sram_6808 | - | 3 |
| 0x1680a-1680b | 2 | sram_680a | - | 2 |
| 0x16812-16813 | 2 | sram_6812 | - | 6 |
| 0x16814-16815 | 2 | sram_6814 | - | 0 |
| 0x16816-16817 | 2 | sram_6816 | - | 10 |
| 0x1681c-1681d | 2 | sram_681c | - | 5 |
| 0x1681e-1681f | 2 | sram_681e | - | 3 |
| 0x16820-16821 | 2 | sram_6820 | - | 3 |
| 0x16822-16823 | 2 | sram_6822 | - | 3 |
| 0x16824-16825 | 2 | sram_6824 | - | 4 |
| 0x16826-16827 | 2 | sram_6826 | - | 3 |
| 0x16828-16829 | 2 | sram_6828 | - | 4 |
| 0x1682a-1682b | 2 | sram_682a | - | 3 |
| 0x1682c-1682d | 2 | sram_682c | - | 2 |
| 0x1682e-1682f | 2 | sram_682e | - | 2 |
| 0x16830-16831 | 2 | sram_6830 | - | 2 |
| 0x16832-16833 | 2 | sram_6832 | - | 2 |
| 0x16834-16835 | 2 | sram_6834 | - | 2 |
| 0x16836-16837 | 2 | sram_6836 | - | 2 |
| 0x16838-16839 | 2 | sram_6838 | - | 2 |
| 0x1683a-1683b | 2 | sram_683a | - | 2 |
| 0x1683c-1683d | 2 | sram_683c | - | 2 |
| 0x1683e-1683f | 2 | sram_683e | - | 2 |
| 0x16840-16841 | 2 | sram_6840 | - | 2 |
| 0x16842-16843 | 2 | sram_6842 | - | 2 |
| 0x16844-16845 | 2 | sram_6844 | - | 2 |
| 0x16846-16847 | 2 | sram_6846 | - | 2 |
| 0x16848-16849 | 2 | sram_6848 | - | 2 |
| 0x1684a-1684b | 2 | sram_684a | - | 2 |
| 0x1684c-1684d | 2 | sram_684c | - | 2 |
| 0x1684e-1684f | 2 | sram_684e | - | 2 |
| 0x16850-16851 | 2 | sram_6850 | - | 2 |
| 0x16852-16853 | 2 | sram_6852 | - | 2 |
| 0x16854 | 1 | sram_6854 | - | 1 |
| 0x16855-1685d | 9 | sram_6855 | - | 0 |
| 0x1685e-1685f | 2 | sram_685e | - | 3 |
| 0x16860-16861 | 2 | sram_6860 | - | 0 |
| 0x16862-16863 | 2 | sram_6862 | - | 1 |
| 0x16864-16865 | 2 | sram_6864 | - | 3 |
| 0x16866-16867 | 2 | sram_6866 | - | 2 |
| 0x16870-16871 | 2 | sram_6870 | - | 5 |
| 0x16872-16873 | 2 | sram_6872 | - | 3 |
| 0x16874-16875 | 2 | sram_6874 | - | 3 |
| 0x16876-16877 | 2 | sram_6876 | - | 4 |
| 0x16878-16879 | 2 | sram_6878 | - | 2 |
| 0x1687a-1687b | 2 | sram_687a | - | 3 |
| 0x1687c-16a4f | 468 | sram_687c | - | 5 |
| 0x17f2e | 1 | sram_7f2e | - | 2 |
| 0x17f2f | 1 | sram_7f2f | - | 1 |
| 0x17f30 | 1 | sram_7f30 | - | 1 |
| 0x17f31 | 1 | sram_7f31 | - | 1 |

## Game code that changes saved values (47)

| Address | Name | Updates |
|---|---|---|
| 4000:0ae1 | copy_into_v6816 *(guessed)* | - |
| 4000:0c1a | writes_17_vars_sram_6836_work_etc *(guessed)* | -, sram_6836_work, sram_6838_work, sram_683a_work, sram_683c_work, sram_683e_work, sram_6840_work, sram_6842_work, sram_6844_work, sram_6846_work, sram_6848_work, sram_684a_work, sram_684c_work, sram_684e_work, sra |
| 4000:0fea | set_sram_0c00_const *(guessed)* | sram_0c00 |
| 4000:106a | add_to_sram_0000_etc *(guessed)* | -, sram_0000, sram_0800, sram_0c00, sram_0c02 |
| 4000:1b3d | set_sram_60b4_const *(guessed)* | sram_60b4 |
| 4000:1d9c | set_sram_60c4_const *(guessed)* | sram_60c4 |
| 4000:2301 | set_sram_7f2e_const *(guessed)* | sram_7f2e |
| 4000:25a9 | write_sram_60b6_etc *(guessed)* | sram_60b6, sram_60b8 |
| 4000:269f | write_sram_6802 *(guessed)* | sram_6802 |
| 4000:26bc | set_bits_sram_6800_etc *(guessed)* | sram_6800, sram_6804 |
| 4000:26d4 | clear_bits_sram_6870 *(guessed)* | sram_6870 |
| 4000:26f8 | write_sram_60b8 *(guessed)* | sram_60b8 |
| 4000:2787 | set_sram_6812_const *(guessed)* | sram_6812 |
| 4000:2798 | set_bits_sram_60b4 *(guessed)* | sram_60b4 |
| 4000:2910 | set_bits_sram_601a *(guessed)* | sram_601a |
| 4000:2980 | set_sram_601a_const *(guessed)* | sram_601a |
| 4000:29e9 | writes_6_vars_sram_60b6_etc *(guessed)* | sram_60b6, sram_60b7, sram_60b8, sram_6802, sram_6804, sram_6812 |
| 4000:2c9d | set_bits_sram_6870_etc *(guessed)* | sram_6870, sram_6876 |
| 4000:3624 | set_bits_sram_60b4_etc *(guessed)* | sram_60b4, sram_60b6, sram_60b8 |
| 4000:36b7 | set_sram_60b6_etc_const *(guessed)* | sram_60b6, sram_60b8 |
| 4000:3953 | set_sram_60b6_etc_const *(guessed)* | sram_60b6, sram_60b8 |
| 4000:3a6e | write_sram_6812 *(guessed)* | sram_6812 |
| 4000:3a80 | set_bits_sram_6828 *(guessed)* | sram_6828 |
| 4000:3ca8 | add_sub_sram_60d7 *(guessed)* | sram_60d7 |
| 4000:3d23 | set_sram_60c4_const *(guessed)* | sram_60c4 |
| 4000:3e70 | add_to_sram_601a_etc *(guessed)* | sram_601a, sram_60b6, sram_60b8, sram_60c4 |
| 4000:3fd0 | set_sram_60d7_const *(guessed)* | sram_60d7 |
| 4000:463e | write_sram_0000 *(guessed)* | sram_0000 |
| 4000:5135 | clear_bits_sram_601a *(guessed)* | sram_601a |
| 4000:5353 | write_sram_6012_etc *(guessed)* | sram_6012, sram_6014, sram_6016, sram_6018 |
| 4000:6860 | writes_6_vars_sram_6870_etc *(guessed)* | sram_6870, sram_6872, sram_6874, sram_6876, sram_6878, sram_687a |
| 4000:6935 | sub_from_sram_6806_etc *(guessed)* | -, sram_6806, sram_6816 |
| 4000:69b7 | add_sub_sram_6816_etc *(guessed)* | -, sram_6816, sram_6824 |
| 4000:6a54 | writes_15_vars_sram_601a_etc *(guessed)* | sram_601a, sram_603e, sram_6062, sram_6086, sram_60aa, sram_60b6, sram_6800, sram_6802, sram_6804, sram_6806, sram_6808, sram_680a, sram_6812, sram_6828, sram_682a |
| 4000:6ab3 | writes_6_vars_sram_681c_etc *(guessed)* | sram_681c, sram_681e, sram_6820, sram_6822, sram_6824, sram_6826 |
| 4000:6b24 | add_to_sram_6816_etc *(guessed)* | sram_6816, sram_681c |
| 4000:6c1b | add_to_sram_6816_etc *(guessed)* | sram_6816, sram_681c |
| 4000:76d6 | set_sram_681e_const *(guessed)* | sram_681e |
| 4000:777e | set_sram_681c_etc_const *(guessed)* | sram_681c, sram_6820, sram_6822, sram_6824, sram_6826 |
| 4000:790d | copy_into_sram_5980 *(guessed)* | sram_5980 |
| 4000:7974 | add_sub_sram_6864 *(guessed)* | -, sram_6864 |
| 4000:7a33 | add_sub_sram_6816_etc *(guessed)* | -, sram_6816, sram_685e, sram_6864 |
| 4000:7b64 | writes_8_vars_sram_5986_etc *(guessed)* | sram_5986, sram_5987, sram_5988, sram_5989, sram_7f2e, sram_7f2f, sram_7f30, sram_7f31 |
| 4000:805e | writes_13_vars_sram_5980_etc *(guessed)* | sram_5980, sram_5982, sram_5984, sram_6800, sram_681c, sram_681e, sram_6820, sram_6822, sram_6824, sram_6826, sram_685e, sram_6862, sram_6864 |
| 4000:81c1 | writes_59_vars_sram_6000_etc *(guessed)* | sram_6000, sram_6002, sram_6004, sram_6006, sram_6008, sram_600a, sram_600c, sram_600e, sram_6010, sram_6012, sram_6014, sram_6016, sram_6018, sram_601a, sram_601c, sram_601e, sram_6020, sram_6022, sram_603e, sram_6062,  |
| 4000:834d | writes_28_vars_sram_5000_etc *(guessed)* | sram_5000, sram_5002, sram_5004, sram_5006, sram_5008, sram_500a, sram_500c, sram_502e, sram_5030, sram_5032, sram_5034, sram_5036, sram_6836_work, sram_6838_work, sram_683a_work, sram_683c_work, sram_683e_work, sram_ |
| 4000:84f8 | writes_59_vars_sram_5280_etc *(guessed)* | -, sram_5280, sram_6004, sram_600e, sram_6010, sram_6012, sram_6014, sram_6016, sram_6018, sram_601a, sram_601c, sram_601e, sram_6020, sram_6022, sram_6024, sram_603e, sram_6040, sram_6062, sram_6064, sram_6086, sram_608 |
