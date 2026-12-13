# Backlog

Ordered by priority. Use `/new-spec "<idea>"` to write a spec for any item.

## Ready to build

_Empty — propose items with `/new-spec`._

## Ideas (not yet specced)

1. Baseline endpoint — serve Mistral-7B via vLLM and compare quality against GPT-4o on BillSum
2. BillSum eval harness — ROUGE-L, BERTScore F1, P95 latency, cost per 1K calls
3. LoRA fine-tuning pipeline — Unsloth + PEFT, BillSum training split, checkpoint saving
4. PubMedQA extension — extend eval harness and inference route to handle QA tasks
5. Quantization comparison — INT4 vs INT8 vs FP16 quality/speed/cost trade-off report
