# Sovereign LLM — Architecture

## System overview

The system has three runtime modes: **inference** (live API serving), **fine-tuning** (batch GPU
job), and **eval** (benchmark harness). Each mode is independent; they share model checkpoints
and the eval metrics store.

```mermaid
flowchart TD
    subgraph API["FastAPI Server (port 8000)"]
        H[/health] --> OK[200 ok]
        S[/summarize] --> IE[InferenceEngine]
        Q[/qa] --> IE
        EL[/evals/latest] --> EM[EvalMetricsStore]
    end

    subgraph Inference["Inference (vLLM)"]
        IE --> VL[vLLM AsyncEngine]
        VL --> M[Open-weight model
Mistral-7B / Llama-3-8B]
    end

    subgraph Finetuning["Fine-tuning (Unsloth + PEFT)"]
        FT[FineTuner] --> US[Unsloth trainer]
        US --> LA[LoRA adapter]
        LA --> CK[Checkpoint]
        CK --> M
    end

    subgraph Evals["Eval Harness"]
        EH[EvalRunner] --> BL[BillSum loader]
        EH --> PQ[PubMedQA loader]
        EH --> IE
        EH --> RG[ROUGE-L]
        EH --> BS[BERTScore]
        EH --> LT[Latency + cost + throughput]
        RG & BS & LT --> EM
    end

    subgraph Baseline["Frontier baseline"]
        IE -.->|optional| OAI[OpenAI GPT-4o]
        IE -.->|optional| ANT[Anthropic Claude]
    end
```

## Data flow — summarization request

```
POST /summarize {"text": "...", "model": "mistral-7b"}
  → InferenceEngine.generate(prompt, model)
  → vLLM AsyncEngine.generate(prompt, SamplingParams)
  → stream tokens → collect → SummarizeResponse
  → record latency + token count to Arize
  → return {"summary": "...", "meta": {"model": "...", "latency_ms": n, "tokens": n}}
```

## Component responsibilities

| Component | File | Responsibility |
|-----------|------|---------------|
| FastAPI app | `src/api/main.py` | Route definitions, request/response models |
| InferenceEngine | `src/inference/engine.py` | vLLM wrapper, model loading, batching |
| FineTuner | `src/finetuning/trainer.py` | Unsloth + PEFT training loop |
| EvalRunner | `src/evals/runner.py` | Runs ROUGE/BERTScore/latency across datasets |
| BillSumLoader | `src/benchmarks/billsum.py` | HuggingFace datasets loader for BillSum |
| PubMedQALoader | `src/benchmarks/pubmedqa.py` | HuggingFace datasets loader for PubMedQA |
| EvalMetricsStore | `src/evals/store.py` | Writes/reads `.factory/runs/eval-*.log` |
