from fastapi import APIRouter, UploadFile, File

import os
import shutil

from app.services.pdf_parser import extract_pdf


router = APIRouter()


UPLOAD_DIR = "app/uploads"


# Create upload directory
os.makedirs(
    UPLOAD_DIR,
    exist_ok=True
)


@router.post("/upload")
async def upload_pdf(
    file: UploadFile = File(...)
):

    # Validate file type
    if not file.filename.lower().endswith(".pdf"):
        return {
            "status": "error",
            "message": "Only PDF files are allowed"
        }


    # Save PDF path
    file_path = os.path.join(
        UPLOAD_DIR,
        file.filename
    )


    # Save uploaded file
    with open(
        file_path,
        "wb"
    ) as buffer:

        shutil.copyfileobj(
            file.file,
            buffer
        )


    # Run MinerU extraction
    extraction_result = extract_pdf(
        file_path
    )


    return {

        "status": "success",

        "message": "PDF uploaded successfully",

        "filename": file.filename,

        "file_path": file_path,

        "extraction": extraction_result

    }