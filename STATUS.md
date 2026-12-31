# Implementation status

**Version:** 0.1.0  
**Status:** Initial local validator implementation; not a complete target-intelligence platform.

## Implemented
- UTF-8 JSON record loading and parse-error handling.
- Structural checks for identifiers, status, sources, evidence, and declared research boundaries.
- Local CLI commands: `validate` and `show`.
- Unit tests and an illustrative example record.

## Not implemented
- Persistent or multi-user registry.
- Crawling, network requests, target scanning, or automated collection.
- Source authenticity or authorization verification.
- Evidence signing or chain-of-custody attestations.
- Scoring, ranking, dashboards, or benchmark execution.
- Formal JSON Schema publication.
- Release artifact signing.

## Verification
CI is configured for Ubuntu and Python 3.11. A passing result will be recorded only after the workflow is observed in GitHub Actions.

## Remaining work
- Add batch registry operations and duplicate-ID detection.
- Publish a formal schema and compatibility tests.
- Add deterministic export and registry integrity checks.
- Select and document a project license.
- Validate installation from a clean environment.
