# REVERSE-ENGINEERING-TARGETS

**HuffmanMainNode | Open research infrastructure**

A local-first registry and validator for documenting candidate software and hardware capabilities for authorized, evidence-led reverse-engineering research.

## Scope
- Register candidate targets and the capability under study.
- Record research basis, public sources, authorization boundaries, and rights concerns.
- Separate documented claims, hypotheses, and reproducible observations.
- Track status without implying proposed work is complete.
- Validate records locally and export portable JSON.

This project manages research records. It does not perform scanning, probing, exploitation, decompilation, or access to third-party systems.

## Quick start
Requires Python 3.11+.

```bash
python -m pip install .
humn-targets validate examples/targets/example.json
humn-targets show examples/targets/example.json
```

Tests:
```bash
python -m pip install -e ".[test]"
python -m pytest
```

## Active study target

- [T-0002 — Accessible multi-engine binary analysis workbench](docs/T-0002-BINARY-ANALYSIS-WORKBENCH.md) — researching public capabilities across IDA Pro, Ghidra, and Rizin; HRI is the independent implementation workstream. The target record is not a claim of product parity or a completed reconstruction.

## Lifecycle
`proposed → assessing → researching → building → validating → released`

A record may also be `paused` or `closed`. Status is descriptive metadata, not proof.

See [docs/SCHEMA.md](docs/SCHEMA.md), [SECURITY.md](SECURITY.md), and [STATUS.md](STATUS.md). This is an initial working local validator, not a complete intelligence platform or security certification.\n\n## License and distribution\n\nMIT. See [LICENSE](LICENSE). The CI pipeline builds source and wheel distributions, checks package metadata, installs the built wheel, and uploads SHA-256 checksums. A successful Actions artifact is not a permanent GitHub Release; version tags and release notes remain a maintainer-controlled publication step.

## Related work
- [REVERSE-ENGINEER-EVERYTHING](https://github.com/HuffmanMainNode/REVERSE-ENGINEER-EVERYTHING) — public campaign and nominations.
- [REVERSE-ENGINEERING-BASE-CAMP](https://github.com/HuffmanMainNode/REVERSE-ENGINEERING-BASE-CAMP) — private research environment.
- [HUFFMANMAINNODE-2027](https://github.com/HuffmanMainNode/HUFFMANMAINNODE-2027) — public project index and engineering standards.

**HuffmanMainNode — Build Beyond the Gates.**
