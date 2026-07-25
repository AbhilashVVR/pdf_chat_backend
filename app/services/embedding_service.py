import ollama


MODEL_NAME = "nomic-embed-text"


def create_embedding(text):

    response = ollama.embeddings(
        model=MODEL_NAME,
        prompt=text
    )

    return response["embedding"]


def create_embeddings(chunks):

    return [
        create_embedding(chunk)
        for chunk in chunks
    ]