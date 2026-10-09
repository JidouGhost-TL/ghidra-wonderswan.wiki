# Scripts

The extensions ship Ghidra scripts in the **WonderSwan** and **V30MZ** categories of the Script
Manager (**Window → Script Manager**). Most are designed for headless use with Ghidra's
`analyzeHeadless`, and take their settings as script arguments.

## Running a script headless

```sh
"$GHIDRA_INSTALL_DIR/support/analyzeHeadless" <project-dir> <project-name> \
    -process "$PROGRAM_NAME" -noanalysis [-readOnly] \
    -postScript <Script>.java <arg1> <arg2> ...
```

- `-process "$PROGRAM_NAME"` opens a program you already imported into the project (use `-import` to
  import and analyse in the same run).
- `-noanalysis` skips auto-analysis, which you usually do not want to repeat.
- `-readOnly` discards changes to the program; use it for scripts that only write files.
- You can chain several `-postScript` options; they run in order.

Use the headless commands for scripts that require arguments. The examples below use `ROM_IMAGE` for the cartridge you select and `PROGRAM_NAME` for the imported program's name in the project. Replace angle-bracket placeholders with your own values; bracketed arguments are optional. Set `GHIDRA_INSTALL_DIR` as described in [Installation](Installation).

## Overview

| Script | Category | Changes the program? | Purpose |
|---|---|---|---|
| [`WSEmulate`](#wsemulate) | WonderSwan | no | Run the emulator and write evidence, traces, RAM dumps, saves and screenshots. |
| [`WSImportTrace`](#wsimporttrace) | WonderSwan | yes | Import Mesen 2 evidence into an analysed program. |
| [`WSMergeRoutines`](#wsmergeroutines) | WonderSwan | yes | Post-analysis: merge routines that analysis split in two. |
| [`WSJumpTableFinish`](#wsjumptablefinish) | WonderSwan | yes | Post-analysis: lock switch statements to their proven targets. |
| [`WSSeedStatic`](#wsseedstatic) | WonderSwan | yes | Post-analysis: find routines that are called directly but were never disassembled. |
| [`WSAssetExport`](#wsassetexport) | WonderSwan | no | Run the emulator and export the screen, tiles, layers, palettes and sprites. |
| [`WSRomTiles`](#wsromtiles) | WonderSwan | no | Render tiles from any ROM offset to a PNG. |
| [`WSViewerSmoke`](#test-scripts) | WonderSwan | no | Self-test of the asset viewer. |
| [`WSTableFixtures`, `WSDirectFixtures`](#test-scripts) | (none) | no | Self-tests of the static code rules on synthetic code. |
| [`V30MZDecodeDiff`](#v30mzdecodediff) | V30MZ | no | Compare the V30MZ decoder with another language. |
| [`V30MZDecompileDemo`](#v30mzdecompiledemo) | V30MZ | no | Decompile selected functions of a memory image, with port labels. |

## Emulation

### WSEmulate

Runs the current program in the built-in emulator and writes evidence files. See
[Emulator](Emulator#running-it-headless-wsemulate) for background.

```
WSEmulate.java <outdir> [frames=1500] [insns/frame=40000] [stopAt|-] [shotEvery=100]
               [saves-dir|-] [input-script|-] [environment|-]
```

| Argument | Meaning |
|---|---|
| `outdir` | Output folder (created if missing). |
| `frames` | Frames to run. |
| `insns/frame` | Instructions per frame in instruction-count mode. |
| `stopAt` | Linear address (hex) at which to stop; `-` = never. |
| `shotEvery` | Screenshot, port dump and RAM dump every N frames; `0` = none. |
| `saves-dir` | Folder with save files to load first (`internal.eeprom`, `cart.eeprom`, `cart.sram`, `cart.flash`, `cart.rtc`). |
| `input-script` | Button script replacing the default Start/A input ([format](Emulator#input)). |
| `environment` | Comma-separated `key=value` settings: `model=mono` or `model=color`, `cyc=0` or `1`, `hp=0` or `1`, `eep=XX`, `owner=NAME[:volume]`, `trace=FROM[:LIMIT]`, `sig=0` or `1` ([details](Emulator#environment-options)). An unknown key is an error. |

Output files:

| File | Contents |
|---|---|
| `coverage.json` | Every executed instruction address: linear address, ROM offset, `CS`, and the `DS`, `ES` and `SS` values seen; plus the banks for code in the bank windows. |
| `edges.tsv` | Observed computed (indirect) calls and jumps, software interrupts and hardware interrupt entries: from, to, target `CS`, kind and count. Direct branches are not listed; static analysis follows those itself. |
| `trace.tsv` | Per-instruction register trace (by default the first 20000 steps; with `cyc=1` also cycle, line and cycle-in-line columns). |
| `banks.json` | Bank register writes, the DMA log, the instruction count, run time and the error, if the run stopped on one. |
| `irqlog.tsv` | Interrupts taken: step, level, line. |
| `ram.bin` | 64 KiB RAM image at the end. |
| `shot_NNNNN.png`, `ports_NNNNN.bin`, `ram_NNNNN.bin` | Screenshot, I/O ports and RAM every `shotEvery` frames. |
| `saves/` | Save hardware contents after the run. |
| `eeprom.log` | Every EEPROM operation and refused request. |
| `framesig.tsv` | Only with `sig=1`: per-frame step count, cycle count and executed-address checksum. |

`coverage.json` and `edges.tsv` together are what the analyzer's *Evidence directory* option reads.

Example:

```sh
"$GHIDRA_INSTALL_DIR/support/analyzeHeadless" proj myproject -process "$PROGRAM_NAME" -noanalysis -readOnly \
  -postScript WSEmulate.java out/emulation 3000 - - 300 - my-input.txt cyc=1
```

If the emulator stops with an error, the script prints the last 64 instructions and still writes
all files, with the error recorded in `banks.json`.

### WSImportTrace

Imports Mesen 2 execution evidence into the current program and applies the same seeding rules
the analyzer uses (executed code, call entries, computed-jump targets, bank overlays), then lets
Ghidra analyse the new code. See [Traces and coverage](Traces-and-coverage).

```
WSImportTrace.java <mesen-evidence-path> [<WSEmulate-dir> | -] [<report-file>]
```

| Argument | Meaning |
|---|---|
| `mesen-evidence-path` | A trace folder (`trace.tsv` + `coverage.tsv`), a lone `.tsv`'s folder, or a `.cdl` file. |
| `WSEmulate-dir` | Optional `WSEmulate` output folder; its `CS` values place code the trace did not cover. |
| `report-file` | Optional JSON-lines report of every decision. **Overwritten**, not appended. |

Use it without `-readOnly` so the result is saved, and with `-noanalysis`.

## Post-analysis scripts

These finish the work of the [repair analyzer](Analyzers#wonderswan-execution-evidence-repair).
`WSMergeRoutines` and `WSJumpTableFinish` must run in **their own headless process after the
analysis process has finished and saved**: changes to function structure made inside the analysis
process are rolled back before the program is saved. Both are idempotent (running them twice is
harmless).

```sh
mkdir -p proj
# 1. import and analyse, writing a report (SetReport.java is a small pre-script of your own, below)
"$GHIDRA_INSTALL_DIR/support/analyzeHeadless" proj myproject -import "$ROM_IMAGE" -scriptPath <scripts-dir> -preScript SetReport.java evidence.jsonl

# 2. separate process: merges, then switch locking
"$GHIDRA_INSTALL_DIR/support/analyzeHeadless" proj myproject -process "$PROGRAM_NAME" -noanalysis \
  -postScript WSMergeRoutines.java evidence.jsonl \
  -postScript WSJumpTableFinish.java evidence.jsonl
```

A pre-script that sets the report file for a headless analysis can be as small as this:

```java
import ghidra.app.script.GhidraScript;
public class SetReport extends GhidraScript {
  @Override public void run() throws Exception {
    setAnalysisOption(currentProgram,
      "WonderSwan Execution Evidence.Evidence report file (JSON lines; empty = none)",
      getScriptArgs()[0]);
  }
}
```

Put it in a folder passed with `-scriptPath`. In the GUI, set the same option under
**Analysis → Auto Analyze... → WonderSwan Execution Evidence**.

### WSMergeRoutines

```
WSMergeRoutines.java [evidence.jsonl | -]
```

Merges routines that analysis split into pieces:

- **M1**: a function reached only by plain jumps from inside one other function, with every exit
  landing back in the two, is merged into it.
- **T1**: a function that ends in a call and whose next byte is another function's entry is merged
  with it (one routine split in two).

Real calls, computed branches, recursion and interrupt handlers prevent a merge. The evidence report
supplies the interrupt handlers; with `-` the script runs without that safeguard and prints a
warning. Its decisions are appended to the report.

### WSJumpTableFinish

```
WSJumpTableFinish.java [evidence.jsonl | -]
```

Run after `WSMergeRoutines`. At switch statements the repair analyzer could not prove, it removes
guessed references that later analysis re-created and locks the switch to the targets execution
actually took (or leaves it as an opaque indirect jump if none were seen). It also re-locks
recovered switches, and splits functions that analysis glued together out of separate switch cases.
It needs the evidence report; with `-` it does nothing and says so.

### WSSeedStatic

```
WSSeedStatic.java [evidence-output-file]
```

Looks in still-undefined ROM bytes for routines that are called directly from known code but were
never disassembled, and adds them when a strict trial decode proves them: every path must end in a
return or join existing code, nothing may jump into the middle of an instruction, and defined data
always wins. It also reserves bounded jump and call tables it can prove. It invents no execution
evidence. Code it adds is marked with the program property `WS_STATIC_UNEXECUTED`. The optional
argument writes its decisions to a **separate file and overwrites it**; do not use the analysis report as this output. Run it after analysis has saved. Its order relative to the merge and switch scripts has not been verified; it is an optional follow-up rather than part of the two-script sequence above.

## Graphics

### WSAssetExport

Runs the program in the emulator, then exports what is on screen.

```
WSAssetExport.java <outdir> [frames=300] [insns/frame=15000]
```

Writes `screen.png`, `tiles_2bpp.png`, `tiles_4bpp.png`, `layer_scr1.png`, `layer_scr2.png`,
`palettes.png`, `sprites.tsv` (index, position, tile, palette, flips, priority, window) and
`summary.txt`. The screen is rendered twice by independent paths and the two must match
(`screen_diff=0` in the summary).

### WSRomTiles

Renders tiles straight from the stored ROM image at a file offset; the bank does not need to be
mapped.

```
WSRomTiles.java <outdir> <offset-hex> [format=2bpp] [arrangement=plain] [bytes=4096] [cols=16] [scale=2]
```

| Argument | Values |
|---|---|
| `offset-hex` | ROM file offset in hex, with or without `0x`. |
| `format` | `2bpp`, `4bpp-planar`, `4bpp-packed` |
| `arrangement` | `plain` (8x8), `8x16`, `16x16row`, `16x16col`, or `WxH:row` / `WxH:col` with W and H counted in 8x8 tiles (for example `2x3:col`) |
| `bytes` | How many bytes to render. |
| `cols` | Cells per row in the output image. |
| `scale` | Pixel zoom. |

Writes `tiles.png` and `info.txt`.

## Test scripts

These are for checking an installation or for development; they do not change your program.

- **WSViewerSmoke**: checks that the asset viewer plugin loads, the decompressor registry works and
  ROM tiles render. Headless it stops at the point where a window would be needed and reports that
  as expected, then prints `PASS`.
- **WSTableFixtures** and **WSDirectFixtures**: build small synthetic programs in memory with the
  current program's language and check the static table and direct-call rules on them. Run them on
  any V30MZ program; they print `PASS checks=N` or stop with the failed check.

## V30MZ scripts

### V30MZDecodeDiff

A differential test of the decoder: decodes the same bytes with two languages (normally
`x86:LE:16:Real Mode` and `V30MZ:LE:16:default`) and classifies every difference.

```
V30MZDecodeDiff.java <langA> <langB> <test-input> <out.jsonl> [hwundef] [all]
```

The `<test-input>` argument is `sweep` (every opcode and ModRM byte, behind every prefix), a file of hex instruction
lines, `dump:<dir>[,<dir>...]` (folders holding a `linear.bin` memory image and a `coverage.json`
block list), `csflow` (a self-test of `csval` handling) or `lengths` (the undefined-encoding length
test). A summary is printed and written to `<out>.summary.json`; the number of `UNEXPLAINED`
differences must be 0.

### V30MZDecompileDemo

```
V30MZDecompileDemo.java <dump-dir> <out.txt> <cs:ip>[,<cs:ip>...]
```

Loads `linear.bin` (the CPU's view of `4000:0000`-`F000:FFFF`) from `dump-dir` into a scratch
program, labels the I/O ports the given functions touch, decompiles those functions and writes the
listing and C output to `out.txt`. Useful to see the port model end to end without a full import.
