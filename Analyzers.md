# Analyzers

The extension adds two analyzers to Ghidra's auto-analysis. Both are **on by default** and both can
also be run on demand with **Analysis → One Shot**. You find their options under
**Analysis → Auto Analyze...** (or **Edit → Program Options → Analyzers**).

| Analyzer | Runs | In one sentence |
|---|---|---|
| **WonderSwan Execution Evidence** | early, before Ghidra's block analysis | Runs the cartridge in the emulator and starts disassembly wherever code actually ran. |
| **WonderSwan Execution Evidence (repair)** | late, after Ghidra's own analyzers | Checks the results against the same evidence and fixes or extends them. |

## Why "execution evidence"?

Static analysis follows calls and jumps from the entry point. WonderSwan games defeat it in several
ways: code is reached through jump tables and function pointers, code runs from switchable ROM bank
windows, and the code segment often is not aligned the way Ghidra's x86 support assumes. Running
the game and recording what executed gives *proof* that an address is the start of an instruction,
which segment registers it ran with, and where each indirect jump went. The analyzers treat that
proof as more reliable than guesses, and every decision they make can be written to a report file.

Each decision is tagged with a short **rule code** (for example `E1`, `J1`). You will see these in
option names, bookmarks and the report; the tables below explain what each one means.

## WonderSwan Execution Evidence

Applies to programs imported with the WonderSwan Cartridge loader using the V30MZ language.

### Options

| Option | Default | What it does |
|---|---|---|
| **Run WSMachine** | on | Run the built-in emulator during analysis to collect evidence. |
| **Frames** | 1500 | How many video frames to emulate (roughly 20 seconds at the usual display rate; instruction-count timing may drift). The input is scripted: Start and A pressed briefly at regular intervals from frame 100. |
| **Instructions per frame** | 15000 | How many CPU instructions make up one frame. This is an instruction budget, not a hardware clock rate. |
| **Evidence directory (WSEmulate output; overrides running)** | empty | Instead of running the emulator, load `coverage.json` and `edges.tsv` from a folder written by the [`WSEmulate`](Scripts#wsemulate) script. Use this to reuse a long or customised run. |
| **Evidence report file (JSON lines; empty = none)** | empty | Write one JSON line per decision to this file. The first analyzer overwrites it; the repair analyzer and the merge/switch scripts append to it. |
| **Classify decode artefacts (rule A1)** | on | Clear disassembly that was never executed and runs into an invalid instruction (bytes are kept, a bookmark explains why). |
| **Code seed file (TSV, rule S1; empty = none)** | empty | Extra starting points from a tab-separated file you provide (see below). |
| **Mesen trace directory or CDL file (empty = none)** | empty | Merge a trace or code/data log recorded in the Mesen 2 emulator. See [Traces and coverage](Traces-and-coverage). |

### What it finds

| Rule | What it does |
|---|---|
| E1 | Every executed address is an instruction start; it is disassembled with the code segment (`CS`) observed there. |
| E2 | Every call and interrupt target that was observed becomes a function entry. |
| E3 | Every target an indirect (computed) jump was seen to take gets a reference, and the jump gets a jump-table override listing them. |
| D1 | A function entry where only one non-zero `DS` (data segment) or `SS` value was seen gets that value as its assumed register value. |
| B2 | Code that ran in the ROM bank windows (`2000:0000`, `3000:0000`) gets an executable overlay block per bank (`ROM0_BANK_xxxx`, `ROM1_BANK_xxxx`) and is disassembled there. |
| B3 | A direct call or jump into a bank window whose target only ever ran under one bank is resolved to that bank's overlay. |
| H1 | Code that ran in work RAM is **not** disassembled (at import time RAM is empty; the game copies code there at run time). Each such run is bookmarked *RAM code, no image yet*. |
| S1 | Entries from the code seed file: rows of class `function` (or `code-strong` with start kind `prologue` / `after-terminator`) become functions; `code-strong`, `executed*` and `code` rows become instruction starts. Other classes, and rows that would conflict with existing code, are reported but not applied. |
| A1 | See the *Classify decode artefacts* option above. |

If the emulator stops with an error part-way through, the evidence gathered before the error is
kept, the last few instructions that led into the error are dropped, and an error bookmark records
what happened. If there is no evidence at all (for example the evidence directory cannot be read),
no instructions are added from execution evidence and an error bookmark says so.

The code seed file is tab-separated, one seed per line, with the columns
`address class method start start_kind ...` (blank lines and lines starting with `#` are skipped).
`address` and `start` are Ghidra addresses in segment:offset form such as `4000:1234`; a function
seed is placed at `start` (or at `address` when `start` is `-`). The `method` column is free text
for your own notes. Each seed's outcome is written to the report.

### When to turn it off or change it

- **Turn off *Run WSMachine*** for a fast, purely static import, or if the emulator cannot run the
  cartridge. The repair analyzer then only sets calling conventions.
- **Raise *Frames*** to reach code that runs later; analysis takes correspondingly longer.
- **Use *Evidence directory*** when you have already run `WSEmulate` with a custom input script,
  saves or environment, or want to re-analyse without paying for the emulator run again.
- **Leave *Instructions per frame* alone** unless you are matching a reference run; it changes how
  much code runs per frame, not the accuracy of the CPU.

## WonderSwan Execution Evidence (repair)

Runs after Ghidra's own analyzers and reuses the evidence from the first analyzer (it does not
run the emulator again).

### Options

| Option | Default | What it does |
|---|---|---|
| **Recover jump tables (rule J1)** | on | Find tables of jump/call targets indexed by a register (switch statements), work out their size, and check them against the observed targets. |
| **Follow code-pointer variables (rules F1-F4)** | on | Find code reached through function-pointer variables, setter functions, the interrupt vector table and pushed return addresses. |
| **Classify unreferenced code after terminators (rules G1/U1)** | on | Disassemble provably valid code that nothing references: dead branches inside a function, and whole unreferenced functions. |
| **Apply default calling convention (rule C1)** | on | Give functions without a user-set signature a register-based calling convention suitable for this code. |

### What it does

**Repairs**

| Rule | What it does |
|---|---|
| N1 | Clears a "does not return" mark on a function when execution shows a call to it returning, and restores the code after the call. |
| E1R | Re-disassembles executed code that later analysis removed. |
| P1 | Removes "phantom" functions whose entry point has no bytes (for example in an empty bank window), and bookmarks the references that created them. |
| E5 | Executed code that ended up outside any function is grouped and given functions. |
| D2 | A near branch that appears to land in another segment is always a mis-decode (a near branch cannot change `CS`); unexecuted ones are re-disassembled with the right segment. |
| A1 | Clears unexecuted runs that end in an invalid instruction (bytes are kept). |

**Recovering more code**

| Rule | What it does |
|---|---|
| J1 (and J1f to J1t) | Jump and call tables addressed through `CS`: finds the table base and index bound, stops at code, other tables, defined data or the end of the ROM, and checks that every observed target is included. Sites it cannot prove are quarantined: guessed references are removed rather than left wrong. |
| F1-F4 | Code-pointer variables: a pair of words holding a far pointer (or a single word for a near pointer) that the code jumps or calls through; constants stored into them become code; "setter" functions whose arguments are stored into such variables have their call-site constants followed; segment:offset values pushed before a far return become code. |
| G1 | Dead code: bytes after an unconditional jump inside a function that decode cleanly and rejoin that function. Disassembled, no new function. |
| U1 | Unreferenced functions: bytes after a return, jump or a run of fill bytes that decode into a complete, well-formed routine with enough supporting evidence. Tagged `WS_UNREFERENCED`; weaker candidates are only reported. |

J1 and F1-F4 repeat until neither finds anything new; G1/U1 run once those are stable; the whole
cycle repeats until nothing changes.

**Making the decompiler output better**

| Rule | What it does |
|---|---|
| D0 | If one `DS` (or `SS`) value dominates the executed code, it replaces the loader's default of 0 across the ROM. |
| D3 | Sets the `CS` register value over every block so `MOV reg,CS` and `PUSH CS` decompile as constants. |
| K1 | Detects code compiled with the LSI C-86 compiler from its function prologues. |
| C1 | Sets the calling convention: `__lsic86` if K1 found LSI C-86 code, otherwise `__wsasm` (a register convention for hand-written assembly). Functions with a signature you or an importer set are left alone. |
| R1 | Infers register return values from how callers use registers after the call. |
| V1 | RAM flags written by an interrupt handler and polled in a waiting loop are moved into a tiny volatile block, so the loop decompiles as a loop instead of being optimised away. |

### Failures are reported, not hidden

Each rule runs on its own. If one fails, the error goes to the analysis log, an error bookmark is
placed at the program's first address, an `ERROR` line is written to the report, and the remaining
rules still run. The final summary line ends with `RULES FAILED: [...]`.

If the first analyzer produced no evidence (it was turned off, or failed), this analyzer only runs
rules K1/C1 (the calling convention).

### When to turn options off

- **Jump tables / code pointers / unreferenced code**: turn off if you want to see only what
  execution and Ghidra's own analysis found, for example to compare results or to investigate a
  wrong decision.
- **Calling convention**: turn off if you are applying your own conventions in bulk.

## The evidence report

Set *Evidence report file* to a path, for example `evidence.jsonl`. Each line is one JSON object
with a `rule` field and details of the decision (address, outcome, reason). The first analyzer
writes the file, the repair analyzer appends to it and closes with a `phase2` summary line, and the
post-analysis scripts [`WSMergeRoutines`](Scripts#wsmergeroutines) and
[`WSJumpTableFinish`](Scripts#wsjumptablefinish) read it and append their own lines. Lines from an
imported Mesen trace carry `"src":"mesen"`.

It is the best place to look when you want to know *why* the extension created (or refused to
create) something at an address.
