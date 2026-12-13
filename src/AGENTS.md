# src/: source-file rules

Extends root `AGENTS.md`. These rules apply to every file under `src/`.

- No `print()` — use `logging.getLogger(__name__)`
- No hardcoded API keys, model paths, or base URLs — read from `pydantic_settings.BaseSettings`
- FastAPI route handlers must be `async def`
- All public functions must have type annotations; return types must be explicit
- Keep inference, fine-tuning, eval, and API layers separate — no cross-imports except through `src/api/`
