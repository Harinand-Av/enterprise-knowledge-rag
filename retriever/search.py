from embeddings.embedder import embed_texts

def retrieve_chunks(query, faiss_index, top_k=3):
    query_embedding = embed_texts([query])[0]
    return faiss_index.search(query_embedding, top_k)
