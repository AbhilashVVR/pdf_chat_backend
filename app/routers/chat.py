from fastapi import APIRouter, HTTPException
from pydantic import BaseModel


from app.services.chroma_service import search_chunks
from app.services.llm_service import generate_answer

from app.services.embedding_service import create_embedding


router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)


class QuestionRequest(BaseModel):
    question: str


@router.post("/")
def ask_question(
    request: QuestionRequest
):

    try:

        question = request.question


        if not question.strip():
            raise HTTPException(
                status_code=400,
                detail="Question cannot be empty"
            )


        # 1. Create embedding for user question

        query_embedding = create_embedding(
            question
        )


        # 2. Search relevant chunks from ChromaDB

        documents = search_chunks(
            query_embedding,
            top_k=3
        )


        if not documents:
            return {
                "question": question,
                "answer": "No relevant information found in the document.",
                "sources": []
            }


        # 3. Prepare context for LLM

        context = "\n\n".join(
            documents
        )


        # 4. Generate answer using Ollama

        answer = generate_answer(
            question,
            context
        )


        return {

            "question": question,

            "answer": answer,

            "sources": documents

        }


    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )