import os
import subprocess

from app.services.chunk_service import split_text
from app.services.embedding_service import create_embeddings
from app.services.chroma_service import store_chunks


BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

EXTRACTED_DIR = os.path.join(
    BASE_DIR,
    "extracted"
)


def extract_pdf(pdf_path):

    os.makedirs(
        EXTRACTED_DIR,
        exist_ok=True
    )

    try:

        command = [
            "mineru",
            "-p",
            pdf_path,
            "-o",
            EXTRACTED_DIR,
            "-b",
            "pipeline",
            "--client-side-output-generation",
            "true"
        ]


        result = subprocess.run(
            command,
            capture_output=True,
            text=True
        )


        if result.returncode != 0:

            return {
                "status": "error",
                "message": result.stderr,
                "logs": result.stdout
            }


        extracted_files = []

        for root, dirs, files in os.walk(EXTRACTED_DIR):

            for file in files:
                extracted_files.append(
                    os.path.join(
                        root,
                        file
                    )
                )


        markdown_files = [
            file
            for file in extracted_files
            if file.endswith(".md")
        ]


        if not markdown_files:

            return {
                "status": "error",
                "message": "MinerU completed but markdown file not found"
            }


        # -----------------------------
        # RAG Processing
        # -----------------------------

        markdown_file = markdown_files[0]


        with open(
            markdown_file,
            "r",
            encoding="utf-8"
        ) as f:

            text = f.read()


        # Split markdown into chunks

        chunks = split_text(
            text
        )


        # Generate embeddings

        embeddings = create_embeddings(
            chunks
        )


        # Store in ChromaDB

        chroma_result = store_chunks(
            chunks,
            embeddings
        )


        return {

            "status": "success",

            "message": "PDF extraction and indexing completed",

            "output_folder": EXTRACTED_DIR,

            "markdown_files": markdown_files,

            "chunks_created": len(chunks),

            "chroma": chroma_result,

            "all_files": extracted_files,

            "logs": result.stdout
        }


    except Exception as e:

        return {
            "status": "error",
            "message": str(e)
        }