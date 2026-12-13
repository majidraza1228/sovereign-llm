# Sovereign LLM

A summarization and QA engine on open-weight models. Baselines Mistral-7B/Llama-3-8B against
frontier APIs (GPT-4o, Claude Sonnet), then improves via LoRA fine-tuning (Unsloth + PEFT),
INT4/INT8 quantization, and vLLM inference. Benchmarked on BillSum and PubMedQA.

```
 Idea → /new-spec → specs/TASK-NNN.md (ready)
              │  /ship-ticket
              ▼
  ┌──────────┐  ┌─────────────┐  ┌─────────────┐  ┌──────────┐
  │ planner  │→ │ test-writer │→ │ builder     │→ │ reviewer │→ PR
  │plan+dsgn │  │ (red tests) │  │ (green src) │  │ (verdict)│
  └──────────┘  └─────────────┘  └─────────────┘  └──────────┘
       every edit → guard hook → lint+typecheck per file
       end of turn → verify-on-stop: make verify must pass
       PR → CI: same verify + approved-spec check
```

## Quick start

```bash
pip install -e ".[dev]"   # install Python dependencies
make verify               # lint + typecheck + tests + coverage
make dev                  # FastAPI server on http://localhost:8000
```

## Stack

| Layer | Tool |
|-------|------|
| Inference | vLLM (open-weight models) |
| Fine-tuning | Unsloth + PEFT (LoRA adapters) |
| Evals | ROUGE-L, BERTScore, latency, cost, throughput |
| Datasets | BillSum (summarization), PubMedQA (QA) |
| API | FastAPI + Pydantic v2 |
| Observability | Arize + OpenTelemetry |
| Containerisation | Docker on GPU VM / Cloud Run |

## API

| Method | Path | Notes |
|--------|------|-------|
| GET | `/health` | `{"status": "ok", "model": "..."}` |
| POST | `/summarize` | `{"text": "...", "model"?: "..."}` → summary |
| POST | `/qa` | `{"question": "...", "context"?: "..."}` → answer |
| GET | `/evals/latest` | latest eval metrics |

## Factory commands (inside Claude)

```
/new-spec "<feature>"           # write a spec
/ship-ticket specs/TASK-NNN-*.md  # run the full pipeline
/parallel-tickets TASK-002 TASK-003
/review-pr
```

**Complete reference:** `docs/REFERENCE-GUIDE.md`
(copy from software-factory or run `/new-spec` to generate project-specific docs)
