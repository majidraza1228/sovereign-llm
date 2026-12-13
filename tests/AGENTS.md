# tests/: test rules

Extends root `AGENTS.md`. These rules apply to every file under `tests/`.

- Use `httpx.AsyncClient(app=app, base_url="http://test")` for route tests
- Name every test function `test_AC<n>_<description>` matching the spec AC number
- Never use `@pytest.mark.skip`, `@pytest.mark.xfail`, or `-k not` to silence tests
- Never lower coverage thresholds — write more tests instead
- Tests must be fully self-contained; no shared mutable state between tests
