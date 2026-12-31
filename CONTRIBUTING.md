# Contributing

Contributions should improve correctness, reproducibility, safety, and maintainability.

## Development
```bash
python -m pip install -e ".[test]"
python -m pytest
```

## Expectations
- Add tests for behavior changes.
- Keep runtime dependencies minimal.
- Do not add network behavior without a documented need and review.
- Preserve the distinction between documented claims, hypotheses, and verified observations.
- Document limitations and compatibility changes.
- Never commit secrets, personal data, confidential material, or unauthorized datasets.

Pull requests should explain the problem, design, tests run, supported environments, and security or licensing implications.
