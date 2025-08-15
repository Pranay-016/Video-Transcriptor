from fastapi import FastAPI, HTTPException, Body, Request
from fastapi.middleware.cors import CORSMiddleware
from process import process_video_from_url, get_gemini_summary
import uvicorn
import traceback
from pydantic import BaseModel
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class VideoRequest(BaseModel):
    video_url: str

app = FastAPI()
GEMINI_API_KEY = "AIzaSyBk3rtvKiucikGvo2B6MtKjmV1DNZOBWjg"

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/process")
async def process_endpoint(request: VideoRequest):
    try:
        logger.info(f"Processing video URL: {request.video_url}")
        result = await process_video_from_url(request.video_url)
        return result
    except Exception as e:
        error_msg = f"Error processing video: {str(e)}\n{traceback.format_exc()}"
        logger.error(error_msg)  # This will show in your server logs
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/process_video/")
async def process_video(request: Request):
    data = await request.json()
    video_url = data["video_url"]
    result = await process_video_from_url(video_url)
    markdown = get_gemini_summary(result["transcription"], result["ocr"], GEMINI_API_KEY)
    return {"markdown": markdown}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
