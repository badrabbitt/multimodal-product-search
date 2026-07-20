# AI-10 specification

## Measurable questions

Can a known relevant catalog item rank in top K for 100 reviewed Vietnamese queries? Can persisted index reload identically? Can known duplicate listings be identified? Can invalid/missing image paths be isolated without failing the batch?

Acceptance: `Recall@1/5/10`, MRR and nDCG computed from 100 query judgments; duplicate precision/recall on a declared pair; category coverage; p95 in-process text-query latency. Image querying is an interface requirement for the planned OpenCLIP provider, but no image encoder weight was downloaded in this offline run.

## Split and leakage

The sample has no trainable model and no train/test claim. For a real catalog, split by normalized product family/image perceptual-hash group before prompt/query generation. Do not allow duplicate family members across query relevance split; otherwise retrieval leaks near-identical images and title text.
