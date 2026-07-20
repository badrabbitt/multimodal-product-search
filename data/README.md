# Data contract

`catalog.csv` fields: `product_id` unique non-empty ID, `title`, `category`, `image_path` optional relative path, `description_vi`. `queries.json` fields: unique `query_id`, `query`, `relevant_product_id`, `category`.

The checked-in sample is synthetic text only. A real ingest must retain source URL/license/date/checksum in a manifest, validate dimensions/decode for every image, write rejects with reason, and never commit raw large data. Missingness: `image_path` is intentionally 100% null in the offline sample; this is an explicit limitation, not a data-quality pass for images.
