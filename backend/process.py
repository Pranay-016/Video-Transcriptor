import os
import whisper
import yt_dlp
import pytesseract
from PIL import Image
import subprocess
from pathlib import Path
import asyncio
import requests

# Configure Tesseract path - adjust this path to match your Tesseract installation
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

OUTPUT_DIR = "C:/Users/Kalyan Tingani/OneDrive/Desktop/video-output"
FRAMES_DIR = os.path.join(OUTPUT_DIR, "frames")

def download_video(url: str, output_path: str):
    try:
        ydl_opts = {
            'format': 'best',
            'outtmpl': output_path
        }
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
    except Exception as e:
        raise Exception(f"Failed to download video: {str(e)}")

def extract_audio(video_path: str, audio_path: str):
    try:
        subprocess.run(["ffmpeg", "-i", video_path, "-q:a", "0", "-map", "a", audio_path], check=True)
    except subprocess.CalledProcessError as e:
        raise Exception(f"Failed to extract audio: {str(e)}")
    except FileNotFoundError:
        raise Exception("FFmpeg not found. Please install FFmpeg and add it to your PATH")

def extract_frames(video_path: str, frames_dir: str):
    try:
        os.makedirs(frames_dir, exist_ok=True)
        subprocess.run(["ffmpeg", "-i", video_path, "-vf", "fps=0.5", f"{frames_dir}/frame_%04d.png"], check=True)
    except subprocess.CalledProcessError as e:
        raise Exception(f"Failed to extract frames: {str(e)}")
    except FileNotFoundError:
        raise Exception("FFmpeg not found. Please install FFmpeg and add it to your PATH")

def run_ocr(frames_dir: str):
    try:
        ocr_results = []
        for fname in sorted(os.listdir(frames_dir)):
            if fname.endswith(".png"):
                path = os.path.join(frames_dir, fname)
                text = pytesseract.image_to_string(Image.open(path))
                ocr_results.append({
                    "frame": fname,
                    "text": text
                })
        return ocr_results
    except Exception as e:
        raise Exception(f"Failed to run OCR: {str(e)}")

def run_whisper(audio_path: str):
    try:
        model = whisper.load_model("base")
        result = model.transcribe(audio_path)
        return result["text"]
    except Exception as e:
        raise Exception(f"Failed to run Whisper: {str(e)}")

def get_gemini_summary(transcription, ocr_data, api_key):
    prompt = (
        "Given the following video transcription and OCR data (with timestamps), "
        "generate a detailed explanation of the video content. Use markdown with headings, "
        "subheadings, bullet points, and serial numbers where appropriate. "
        "Be as informative as possible.\n\n"
        "Transcription:\n"
        f"{transcription}\n\n"
        "OCR Data:\n"
        f"{ocr_data}\n"
    )
    url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent"
    headers = {"Content-Type": "application/json"}
    data = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"responseMimeType": "text/markdown"}
    }
    params = {"key": api_key}
    response = requests.post(url, headers=headers, json=data, params=params)
    response.raise_for_status()
    return response.json()["candidates"][0]["content"]["parts"][0]["text"]

async def process_video_from_url(video_url: str):
    try:
        Path(OUTPUT_DIR).mkdir(exist_ok=True)
        video_path = os.path.join(OUTPUT_DIR, "video.mp4")
        audio_path = os.path.join(OUTPUT_DIR, "audio.mp3")

        # Step 1: Download
        # await asyncio.to_thread(download_video, video_url, video_path)

        # Step 2: Extract
        # await asyncio.to_thread(extract_audio, video_path, audio_path)
        # await asyncio.to_thread(extract_frames, video_path, FRAMES_DIR)

        # Step 3: Process
        transcript = await asyncio.to_thread(run_whisper, audio_path)
        ocr_data = await asyncio.to_thread(run_ocr, FRAMES_DIR)

        return {
            "transcription": transcript,
            "ocr": ocr_data
        }
    except Exception as e:
        raise Exception(f"Video processing failed: {str(e)}")
