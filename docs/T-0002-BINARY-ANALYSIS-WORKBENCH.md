# T-0002 — Accessible multi-engine binary analysis workbench

**Status:** RESEARCHING  
**Research owner:** HuffmanMainNode  
**Primary implementation:** [Huffman Reverse Intelligence](https://github.com/HuffmanMainNode/Huffman-Reverse-Intelligence)  
**Evidence registry:** `T-0002.json`  
**Last source review:** 2027-01-01

## 1. The capability under study

Deliver an independent, local-first workbench that makes advanced binary-analysis workflows practical for individuals, educators, small businesses, and independent research teams.

The research target is a capability class, not a request to clone a vendor product. IDA Pro is the commercial workflow reference; Ghidra and Rizin demonstrate that substantial analysis capabilities can be delivered through open-source projects. HRI should independently integrate and extend properly licensed components while preserving clear attribution and engine boundaries.

### Observable capability requirements

| Capability | Why it matters | Initial acceptance evidence |
|---|---|---|
| Artifact intake and immutable identity | Establish exactly what was examined | SHA-256, byte size, input cap, format hint |
| Object-format parsing | Identify executable structure | Bounded ELF, PE/COFF, Mach-O metadata and malformed-input tests |
| Instruction decoding | Convert bytes into architecture-aware instructions | Decoder output matches licensed golden fixtures |
| Function and symbol discovery | Navigate large programs | Precision/recall against labeled fixture corpus |
| Cross-references and call graphs | Understand relationships | Deterministic graph export and reference validation |
| Control-flow graphs | Explain execution structure statically | Basic-block/edge correctness on known fixtures |
| Decompiler interoperability | Raise analysis abstraction | Optional adapters; no proprietary code copied or bundled |
| Headless automation | Enable CI and repeatable batch analysis | Stable CLI/API and machine-readable results |
| Evidence and provenance | Make findings auditable | Artifact digest, tool versions, methods, source links, warnings |
| Extensibility | Support specialist engines | Versioned plugin/adapter contract with capability declarations |

## 2. Public-source findings

### IDA Pro / Hex-Rays

Official materials describe a combined disassembler, decompiler, debugger, scripting ecosystem, headless/library workflows, and support across many processor families. The official product page also describes multiple license tiers and plan-dependent decompiler availability. These are vendor-published feature descriptions; HRI has not independently benchmarked them.

Research implication: the access barrier is not just instruction decoding. It includes persistent analysis databases, high-level pseudocode, automation, debugging, plugin ecosystems, and team/headless workflows.

Sources:
- https://hex-rays.com/ida-pro
- https://docs.hex-rays.com/getting-started/basic-usage

### Ghidra

The public NSA-maintained repository describes disassembly, decompilation, graphing, scripting, multiple processor formats, interactive and automated use, and extensibility. It is already open source under Apache-2.0.

Research implication: HRI must not claim that the existence of Ghidra proves a missing open-source capability. HRI's differentiation must be measurable: local-first packaging, evidence provenance, clean interfaces, reproducible workflows, and optional specialist engines.

Source: https://github.com/NationalSecurityAgency/ghidra

### Rizin

Rizin describes itself as a free and open-source reverse-engineering framework, with a command-line analysis workflow and the Cutter GUI. Its handbook describes disassembly, debugging, scripting, and utilities.

Research implication: HRI should evaluate Rizin as an optional external engine or adapter rather than rewrite an existing capability without a clear reason. Preserve its license and notices if ever bundled; invoking a user-installed tool is a separate integration model from redistributing it.

Sources:
- https://rizin.re/
- https://book.rizin.re/src/introduction/overview.html

## 3. HRI baseline at the start of this study

The first public implementation slice is now merged into HRI's default branch (PR #4, merge commit `9d1b434e7da3308b321266643e020202caf6b936`). It contains:

- Rust local-file intake and streaming SHA-256.
- Bounded prefix signature identification.
- Bounded ELF32/ELF64 metadata parsing.
- Bounded PE32/PE32+ COFF and optional-header metadata parsing.
- Python CLI commands: `inspect`, `elf-info`, and `pe-info`.
- Versioned JSON output, tests, Linux/Windows CI, dependency/license checks, and SBOM generation.

It does **not** yet implement instruction decoding, disassembly, function discovery, xrefs, call graphs, CFGs, decompilation, debugging, dynamic analysis, a sandbox, or a benchmark corpus. The first slice is artifact intake, not a reverse-engineering engine. See HRI's [decoder-engine evaluation](https://github.com/HuffmanMainNode/Huffman-Reverse-Intelligence/blob/main/docs/DECODER-ENGINE-EVALUATION.md): Capstone is selected for a feature-gated integration spike, but is not yet integrated.

## 4. Proposed architecture

1. **Intake layer (Rust):** bounded reads, digest, file identity, format hint, parser limits.
2. **Format layer:** ELF, PE/COFF, Mach-O and later formats, each with bounded table parsing and explicit unsupported states.
3. **Decoder adapters:** vetted architecture decoders behind a stable architecture-neutral instruction schema.
4. **Analysis graph:** functions, blocks, edges, references, symbols, relocations, and uncertainty.
5. **Higher-level recovery:** types, calling conventions, data flow, and optional decompiler adapters.
6. **Evidence ledger:** immutable artifact identity, toolchain identity, methods, findings, confidence, warnings, and reproducible references.
7. **Automation interface:** CLI first; stable local API and ZERG task adapter only after schema and isolation gates.
8. **Optional external engines:** Ghidra/Rizin adapters invoke separately installed software; no upstream source is copied or re-licensed.

No input artifact is executed by the static-analysis pipeline. Dynamic analysis, if ever proposed, is a separate project phase requiring a disposable, independently reviewed sandbox.

## 5. First implementation sequence

### P0 — Public alpha foundation
- Port the existing Apache-2.0 Rust/Python intake implementation into a public PR.
- Re-run exact-head Linux and Windows CI.
- Verify all copied dependencies, licenses, notices, and workflow pins.
- Review filesystem edge cases, including Windows reparse points and parent-component traversal.
- Publish a truthful capability matrix.

### P1 — Object structure
- Validate ELF program/section table bounds, entry sizes, extended numbering, and string-table references.
- Add bounded section/segment inventory and relocation metadata.
- Validate PE data directories and section ranges with checked arithmetic.
- Add Mach-O thin/fat header and load-command parsing.
- Add fuzzing/property tests for malformed and adversarial input.

### P2 — Instruction decoding
- Evaluate Capstone and LLVM MC for architecture coverage, packaging, license obligations, correctness, and maintenance.
- Define architecture-neutral instruction records.
- Preserve undecodable bytes and ambiguity rather than guessing.
- Build golden fixtures with ground-truth disassembly.

### P3 — Program structure
- Function-boundary hypotheses with evidence and confidence.
- Basic blocks, CFGs, references, and graph exports.
- Differential evaluation against Ghidra and Rizin on the same fixtures.

### P4 — Deeper reconstruction
- Type and calling-convention recovery.
- Data-flow summaries and decompiler adapters.
- Analyst correction and evidence-linked pseudocode.
- Benchmark correctness, coverage, speed, memory, and stability.

## 6. Benchmark rules

- Use synthetic programs, public-domain samples, permissively licensed projects, or samples with explicit redistribution permission.
- Record source, license, compiler, flags, architecture, expected output, and fixture digest.
- Compare tools on the same hardware, input, and analysis scope.
- Separate parser success, decoder coverage, function recovery, CFG correctness, and decompilation quality.
- Report failures and unsupported cases, not only successful examples.
- Do not claim parity or superiority until independent reproduction.

## 7. Rights, safety, and publication constraints

- Public documentation and authorized test inputs only.
- No bypassing authentication, DRM, licensing restrictions, or access controls.
- No confidential binaries, leaked source, credentials, private datasets, or trade secrets.
- Third-party engines remain separate unless redistribution terms are explicitly reviewed.
- No malware execution or exploit development is part of this target.
- Any security-sensitive finding is handled through responsible disclosure and a separate publication review.

## 8. Decision gates

HRI may progress from research to implementation only when the target's rights basis, test corpus, supported formats, dependency licenses, and measurable acceptance criteria are documented. A green CI run validates only its configured tests; it does not establish broad reverse-engineering capability.

## 9. Sources and evidence

See [T-0002.json](../examples/targets/T-0002.json) for machine-readable source provenance and evidence labels. Public sources are vendor or project statements unless explicitly marked as independently reproduced.
