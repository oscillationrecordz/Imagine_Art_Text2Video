from fastapi import FastAPI, HTTPException, Form, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from io import BytesIO
import io
import base64
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
import requests
from PIL import Image
import json


# Initialize FastAPI app
app = FastAPI()

# CORS Middleware for Cross-Origin Requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust this for specific origins in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Directory for Jinja2 templates
templates = Jinja2Templates(directory="templates")

# MidJourney-like API details
# POST https://api.vyro.ai/v2/image/generations

API_URL = "https://api.vyro.ai/v2/video/text-to-video"
STATUS_API_URL = "https://api.vyro.ai/v2/video/status"  # Add status API URL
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
            print(response_data)
            return JSONResponse(content={"id": response_data["id"]})
        else:
            raise HTTPException(
                status_code=response.status_code,
                detail=f"Error from API: {response.text}",
            )
    except Exception as e:
        print(f"Error: {e}")
        raise HTTPException(status_code=500, detail=f"Error generating video: {str(e)}")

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
            return response.json()
        else:
            raise HTTPException(
                status_code=response.status_code,
                detail=f"Error checking status: {response.text}"
            )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error checking status: {str(e)}")

@app.get("/")
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

# Uncomment this if you want a simple welcome message at the root
# @app.get("/")
# async def root():
#     return {"message": "Welcome to the MidJourney-like Image Generator API!"}
