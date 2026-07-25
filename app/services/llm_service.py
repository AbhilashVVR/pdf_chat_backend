import ollama


def generate_answer(question, context):

    prompt = f"""
You are a helpful assistant.

Answer the question using only the provided context.
If the answer is not available in the context, say:
"I could not find this information in the document."

Context:
{context}


Question:
{question}


Answer:
"""


    response = ollama.chat(
        model="llama3.1:8b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )


    return response["message"]["content"]