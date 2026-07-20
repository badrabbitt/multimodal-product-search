# Metric definitions

Recall@K is the proportion of judged queries whose relevant item occurs within K. MRR is mean reciprocal rank; nDCG@10 equals reciprocal rank here because each sample query has one relevant item. Duplicate precision/recall use declared duplicate pairs. p95 latency is the 95th percentile of per-query in-process ranking time, excluding process startup and HTTP transport.
