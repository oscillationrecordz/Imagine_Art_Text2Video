from fastapi import FastAPI, HTTPException, Form, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
import requests
import json

app = FastAPI()

# Enable CORS for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Replace with frontend domain in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Jinja2 templates directory
templates = Jinja2Templates(directory="templates")

# API credentials and URLs
API_URL = "https://api.vyro.ai/v2/video/text-to-video"
STATUS_API_URL = "https://api.vyro.ai/v2/video/status"
SECRET_KEY = "vk-ipy2gCDPyLY6wFBzFrHB32TrUVBt4nJcTKhYc1LJwvUiS7x"

class VideoPrompt(BaseModel):
    prompt: str

@app.post("/generate-video")
async def generate_video(
    prompt: str = Form(...),
    style: str = Form("imagine-v1"),
    aspect_ratio: str = Form("1:1")
):
    try:
        payload = {
            "prompt": (None, prompt),
            "style": (None, style),
            "aspect_ratio": (None, aspect_ratio),
        }
        headers = {
            "Authorization": f"Bearer {SECRET_KEY}",
        }

        response = requests.post(API_URL, files=payload, headers=headers)
        if response.status_code == 200:
            response_data = response.json()
            return JSONResponse(content={"id": response_data["id"]})
        else:
            raise HTTPException(status_code=response.status_code, detail=response.text)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/check-status/{video_id}")
async def check_status(video_id: str):
    try:
        headers = {
            "Authorization": f"Bearer {SECRET_KEY}",
        }
        response = requests.get(f"{STATUS_API_URL}/{video_id}", headers=headers)
        if response.status_code == 200:
            print(response.text)

            # Parse the JSON from response.text
            data = json.loads(response.text)

            # Extract the video generation URL
            video_url = data["video"]["url"]["generation"]

            # Print the extracted URL
            print(video_url)

            return video_url
        else:
            raise HTTPException(status_code=response.status_code, detail=response.text)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})
