# Multimodal Product Search (AI-10)

Tìm sản phẩm từ mô tả tiếng Việt (và kiến trúc sẵn sàng cho ảnh), phát hiện listing gần trùng, lọc metadata, và lưu index bền vững.

## Bài toán và phạm vi

Người mua cần tìm sản phẩm khi từ khoá không chuẩn. Bản chạy được trong repository dùng feature-hashing deterministic CPU làm baseline offline; adapter OpenCLIP/FAISS là hướng mở rộng, không được báo cáo như đã chạy. Non-goals: nhận diện người, scraping thương mại, và khẳng định chất lượng production từ sample tổng hợp.

```mermaid
flowchart LR
  C[Catalog CSV + image paths] --> V[Schema/image validation]
  V --> E[Embedding provider]
  E --> I[Persisted vector index]
  Q[Vietnamese text or image query] --> E
  I --> R[cosine rank + category filter]
  R --> A[FastAPI / Streamlit-ready consumer]
```

## Chạy nhanh

```bash
python3 -m pip install -e '.[dev,api]'
make data build evaluate test demo
```

Sau đó mở `http://127.0.0.1:8000/docs`; `GET /health` và `GET /search?q=áo%20đỏ` là contract demo.

## Dữ liệu

`data/sample` là catalog tổng hợp nhỏ, không chứa ảnh thương mại hay PII, phục vụ CI offline. Không đại diện cho dataset fashion mở đầy đủ. Xem [data/README.md](data/README.md) và `THIRD_PARTY_NOTICES.md`.

## Kết quả đo

Chỉ số thực đo sau `make evaluate` nằm tại [reports/metrics.json](reports/metrics.json). Sample có đúng 100 query và một cặp duplicate nội dung; đây là smoke/evaluation evidence, không phải benchmark ngoài đời.

## Cấu trúc

- `src/mps`: index, truy hồi, CLI và API.
- `scripts`: tạo sample và đánh giá tái lập.
- `tests`: unit/integration smoke tests.
- `docs`: kiến trúc, quyết định, interview guide, data quality.

## Tham khảo

- [OpenCLIP](https://github.com/mlfoundations/open_clip) (MIT)
- [FAISS](https://github.com/facebookresearch/faiss) (MIT)
- [FastAPI](https://fastapi.tiangolo.com/) (MIT)

Ngày truy cập: 2026-07-20.
