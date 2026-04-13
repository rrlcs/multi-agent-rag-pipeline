from retrieval.embedder import embed
from retrieval.pinecone_store import init_index

index = init_index()

def search(query, k=3):
    query_embedding = embed([query])[0]

    results = index.query(
        vector=query_embedding.tolist(),
        top_k=k,
        include_metadata=True
    )

    return [match["metadata"]["text"] for match in results["matches"]]