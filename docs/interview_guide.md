# Interview guide

1. **Cosine similarity là gì?** Tích vô hướng của hai vector đã chuẩn hoá L2.
2. **Vì sao normalize embedding?** Làm ranking bất biến với độ lớn vector.
3. **Recall@K khác MRR?** Recall chỉ cần xuất hiện trong K; MRR phạt rank thấp hơn.
4. **nDCG dùng khi nào?** Khi có graded/multiple relevance.
5. **Cross-modal retrieval?** Đưa ảnh và text vào không gian chung.
6. **CLIP học thế nào?** Contrastive learning trên các cặp ảnh-text.
7. **ANN trade-off?** Đổi recall lấy độ trễ/bộ nhớ qua IVF/HNSW parameters.
8. **FAISS hay Qdrant?** FAISS embedded batch; Qdrant service/filter/operations.
9. **Filter trước hay sau rank?** Filter trước để đảm bảo ràng buộc metadata.
10. **Duplicate leakage?** Nhóm bằng product family/phash trước khi split.
11. **Image invalid handling?** Decode, log reject reason, tiếp tục batch valid.
12. **Prompt Vietnamese risk?** Tokenization, diacritics, domain terms khác distribution pretrain.
13. **Index persistence safety?** Version vectors, metadata schema, provider and checksum together.
14. **p95 nghĩa gì?** 95% request không chậm hơn giá trị đó.
15. **Privacy concern?** Không ingest PII; constrain URLs/licenses; audit retained metadata.
