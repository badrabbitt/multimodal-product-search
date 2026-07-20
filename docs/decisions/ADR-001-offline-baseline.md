# ADR-001: Offline-first deterministic baseline

## Context

CI must not download large model weights and the environment may have no GPU/network.

## Decision

Use normalized feature hashing + NumPy cosine index as the baseline, persist vectors and metadata; make OpenCLIP/FAISS an optional, separately benchmarked provider.

## Trade-offs

The baseline proves data/index/API contracts but is not a semantic image-text model. It is deliberately not compared numerically to OpenCLIP until weights and a licensed image dataset are available.
