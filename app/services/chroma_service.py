import chromadb


CHROMA_PATH = "app/chroma_db"

COLLECTION_NAME = "documents"


client = chromadb.PersistentClient(
    path=CHROMA_PATH
)


collection = client.get_or_create_collection(
    name=COLLECTION_NAME
)


def store_chunks(
    chunks,
    embeddings
):
    """
    Store PDF chunks and embeddings into ChromaDB
    """

    ids = []

    for i in range(len(chunks)):
        ids.append(
            f"chunk_{i}"
        )


    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=embeddings
    )


    return {
        "stored_chunks": len(chunks)
    }



def search_chunks(
    query_embedding,
    top_k=3
):
    """
    Retrieve relevant chunks for RAG
    """

    results = collection.query(
        query_embeddings=[
            query_embedding
        ],
        n_results=top_k
    )


    documents = results.get(
        "documents",
        []
    )


    if documents:
        return documents[0]


    return []