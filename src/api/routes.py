import os
import shutil
from src.agents import summarizer
from fastapi import APIRouter, UploadFile, File
from fastapi.responses import FileResponse 
from src.agents.content_extractor import ContentExtractor 
from src.agents.summarizer import Summarizer 
from src.agents.slide_generator import SlideGenerator

router = APIRouter()
UPLOAD_DIR = "uploads/"

os.makedirs(UPLOAD_DIR,exist_ok=True)

OUTPUT_DIR = "output/"

os.makedirs(OUTPUT_DIR, exist_ok=True)

@router.post("/upload/")
async def upload_file(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {
        "message": "File uploaded successfully",
        "filename": file.filename
    }




@router.post("/generate/")
def generate_presentation():

    extractor = ContentExtractor()

    extracted_content = extractor.extract_text_from_directory()

    summarizer = Summarizer()

    slide_generator = SlideGenerator(
        output_dir=OUTPUT_DIR
    )

    for filename, text in extracted_content.items():

        summary = summarizer.summarize_text(text)

        summary_points = summary.split("\n")

        

    pptx_path = os.path.join(
        OUTPUT_DIR,
        "generated_presentation.pptx"
    )

    return {
        "message": "Slides generated!",
        "download_url": f"/download/?filename={pptx_path}"
    }


@router.get("/download/")
async def download_presentation(filename : str):
    """Download The Generated PowerPoint Presentation"""
    return FileResponse(filename, media_type="application/vnd.openxmlformats-officedocument.presentationalml.presentation",filename="AI_Presentation.ppt")

