# Target record schema

Records are UTF-8 JSON objects. The validator checks structure; it does not prove that sources are authentic, access is authorized, or claims are correct.

## Required fields

| Field | Type | Meaning |
|---|---|---|
| target_id | string | Stable ID in T-0001 format |
| name | string | Target or capability name |
| capability | string | Narrow behavior under investigation |
| user_problem | string | Concrete problem research addresses |
| status | string | Lifecycle value |
| research_basis | string | Permitted research basis |
| sources | array | URL, access_basis, checked_on |
| evidence | array | Claim, basis, and evidence label |

## Status values
`proposed`, `assessing`, `researching`, `building`, `validating`, `released`, `paused`, `closed`.

## Evidence labels
- `verified`: supported by a reproducible observation with method and environment recorded.
- `documented`: stated in an identified public source, not independently tested.
- `hypothesis`: plausible but unverified.
- `blocked`: cannot currently be tested or published because of a stated constraint.

The optional `boundaries` object requires author declarations that authorization was reviewed and prohibited materials were excluded. These declarations are not automated authorization checks.
