# Sovereign LLM — Developer Guide

## Why this project

This project answers the question every AI team faces: **when should you use a frontier API, and
when should you run your own model?** The factory gives you a reproducible answer: baseline the
open model, measure the gap, close it with fine-tuning or quantization, and track every trade-off
(quality, latency, cost, throughput) over time.

## Capability table

| Capability | Status | Key file |
|------------|--------|----------|
| Health endpoint | ready | `src/api/main.py` |
| vLLM inference | todo | `src/inference/engine.py` |
| BillSum eval | todo | `src/benchmarks/billsum.py`, `src/evals/runner.py` |
| LoRA fine-tuning | todo | `src/finetuning/trainer.py` |
| PubMedQA eval | todo | `src/benchmarks/pubmedqa.py` |
| Quantization comparison | todo | `src/inference/quant.py` |
| Arize observability | todo | `src/api/telemetry.py` |

## Technical concepts

### 1. vLLM async engine
vLLM runs a background process that serves model inference with continuous batching. Use
`AsyncLLMEngine.from_engine_args()` to load; call `engine.generate(prompt, SamplingParams)` and
async-iterate the output tokens. Never load the model inside a request handler — load once at
startup via FastAPI lifespan.

### 2. LoRA fine-tuning with Unsloth
Unsloth patches the HuggingFace `Trainer` with 2× speedup and 60% less VRAM. Use
`FastLanguageModel.from_pretrained()` then `get_peft_model()` with `LoraConfig`. After training,
`model.save_pretrained(output_dir)` saves the adapter; merge with `merge_and_unload()` before
serving with vLLM.

### 3. ROUGE-L and BERTScore
ROUGE-L measures longest common subsequence overlap — good for summarization length matching.
BERTScore uses BERT embeddings to measure semantic similarity — better for paraphrase tolerance.
Use HuggingFace `evaluate.load("rouge")` and `evaluate.load("bertscore")`. Run both; report F1.

### 4. INT4 quantization
Quantization reduces model size (7B FP16 ≈ 14 GB → INT4 ≈ 4 GB) at a small quality cost. Use
`BitsAndBytesConfig(load_in_4bit=True)` for HuggingFace or `--quantization awq` for vLLM.
Always run the full eval harness after quantization to measure the quality delta.

### 5. P95 latency and cost tracking
Record `time.perf_counter()` before and after each inference call. Store in a ring buffer; compute
P95 from the last 1,000 calls. Cost = (prompt_tokens + completion_tokens) × price_per_token for
frontier APIs; for open models, cost = GPU-hours × hourly_rate / total_requests.

## Quick start

```bash
# 1. Install
pip install -e ".[dev]"

# 2. Run tests
make test

# 3. Start API
make dev  # http://localhost:8000/health

# 4. Run evals (once GPU is configured)
make eval
```

## Running tests

```bash
make test                  # all tests with coverage
make test ARGS="-k health"  # single test
pytest tests/test_health.py -v  # verbose single file
```

Tests use `httpx.AsyncClient(transport=ASGITransport(app=app))` — no live server needed.

## Adding a new inference route

1. Write a spec: `/new-spec "Add /summarize endpoint"`
2. Add Pydantic request/response models to `src/api/main.py`
3. Add the route handler (async def, explicit status_code)
4. Write tests in `tests/test_summarize.py` using `AsyncClient`
5. Run `make verify`

## Deployment (GPU VM)

```bash
# 1. Build the image
docker build -t sovereign-llm:latest .

# 2. Run on GPU host
docker run --gpus all -p 8000:8000 --env-file .env sovereign-llm:latest

# 3. Verify
curl http://localhost:8000/health
```

## Debugging

| Problem | Cause | Fix |
|---------|-------|-----|
| `CUDA out of memory` | Model too large for GPU VRAM | Use INT4 quantization or a smaller model |
| `vLLM not installed` | Optional dependency not installed | `pip install vllm` on GPU host |
| `ImportError: unsloth` | Unsloth not installed | `pip install unsloth` on GPU host |
| `make typecheck` fails | Missing type stubs for ML libs | Add `# type: ignore` for external libs without stubs |
| Slow first request | Model loading on first call | Use FastAPI lifespan to pre-load model at startup |
