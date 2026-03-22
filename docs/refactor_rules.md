# Refactor Rules

- Do not change API endpoint paths, request keys, response keys, or HTTP status codes.
- Do not change business outcomes for identical inputs.
- Use tests in `tests/contract/` as the compatibility gate.
- Internal improvements are allowed: naming, splitting modules, replacing implementations, adding type hints, and adding tests.
