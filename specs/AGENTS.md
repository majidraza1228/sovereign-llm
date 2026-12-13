# specs/: spec rules

Extends root `AGENTS.md`. These rules apply to every file under `specs/`.

- Status flow: draft → ready → planned → in_progress → in_review → done
- Every AC must be Given/When/Then and independently testable with `httpx.AsyncClient`
- Scope Out must be explicit — at least two items
- Design and Implementation plan are written by the planner agent, not by humans
- Review notes are written by the reviewer agent; only the reviewer sets the verdict
