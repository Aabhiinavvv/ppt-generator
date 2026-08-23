import os
import shutil
from agents import summarizer
from fastapi import APIRouter, UploadFile, File
from fastapi.responses import FileResponse 
from src.agents.content_extractor import ContentExtractor 
from src.agents.summarizer import Summarizer 
from src.agents.slide_generator import SlideGenerator

router = APIRouter()
UPLOAD_DIR = "uploads/"

os.makedirs(UPLOAD_DIR,exist_ok=True)

@router.post("/upload/")
async def generate_presenation():
    extractor = ContentExtractor()
    extracted_content  = extractor.extract_from_directory()
    summarizer = Summarizer()
    slide_generator = SlideGenerator(output_dir="output/")


    for filename,text in extracted_content.items():
        summary = summarizer.summarize_text(text)
        summary_points = summary.split("\n")

    pptx_path = "output/generated_presentation.pptx"
    return {"message" : "Slides generated!","download_url": f"/download/?filename={pptx_path}"}

@router.get("/download/")
async def download_presentation(filename : str):
    """Download The Generated PowerPoint Presentation"""
    return FileResponse(filename, media_type="application/vnd.openxmlformats-officedocument.presentationalml.presentation",filename="AI_Presentation.ppt")

