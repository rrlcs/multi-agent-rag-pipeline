import uuid
from retrieval.embedder import embed
from retrieval.pinecone_store import init_index

index = init_index()

def upsert_texts(texts):
    embeddings = embed(texts)

    vectors = []
    for i, text in enumerate(texts):
        vectors.append({
            "id": str(uuid.uuid4()),
            "values": embeddings[i].tolist(),
            "metadata": {"text": text}
        })

    index.upsert(vectors=vectors)