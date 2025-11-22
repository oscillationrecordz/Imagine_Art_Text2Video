# Imagine Art - Text to Video

A FastAPI-based web application that converts text prompts into videos using the Vyro.ai API.

## Features

- Text-to-video generation using AI
- RESTful API endpoints for video generation and status checking
- Web interface for easy interaction
- Support for different styles and aspect ratios

## Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/oscillationrecordz/Imagine_Art_Text2Video.git
cd Imagine_Art_Text2Video
```

### 2. Create Virtual Environment
```bash
python -m venv env
```

### 3. Activate Virtual Environment

**Windows:**
```bash
.\env\Scripts\activate
```

**Linux/Mac:**
```bash
source env/bin/activate
```

### 4. Install Dependencies
```bash
pip install fastapi motor jinja2 uvicorn itsdangerous python-multipart requests Pillow
```

Or install from requirements file:
```bash
pip install -r requirements.txt
```

### 5. Configure API Token

Open `main.py` and replace the `SECRET_KEY` on line 26 with your Vyro.ai API token:
```python
SECRET_KEY = "your-api-token-here"
```

### 6. Run the Application
```bash
uvicorn main:app --reload
```

The application will be available at `http://localhost:8000`

## How to Get API Token

To use this application, you need a Vyro.ai API token. Here's how to get one:

1. **Visit Vyro.ai Website**: Go to [Vyro.ai](https://vyro.ai) or their official website
2. **Sign Up/Login**: Create an account or log in to your existing account
3. **Navigate to API Section**: Look for the "API" or "Developer" section in your account dashboard
4. **Generate API Key**: 
   - Go to your account settings or API dashboard
   - Click on "Generate API Key" or "Create Token"
   - Copy the generated token (it should start with `vk-`)
5. **Configure the Token**: 
   - Open `main.py` file
   - Replace the `SECRET_KEY` value on line 26 with your API token:
     ```python
     SECRET_KEY = "your-api-token-here"
     ```
   - Alternatively, you can store it in `secret_key.txt` and load it from there (make sure this file is in `.gitignore`)

**Note**: Keep your API token secure and never share it publicly or commit it to version control.

## API Endpoints

### POST `/generate-video`
Generate a video from a text prompt.

**Parameters:**
- `prompt` (required): Text description of the video
- `style` (optional): Video style (default: "imagine-v1")
- `aspect_ratio` (optional): Aspect ratio (default: "1:1")

### GET `/check-status/{video_id}`
Check the status of a video generation and get the video URL.

## Example Usage

**Example Prompt:**
```
Horse riding on mars
```

## Project Structure

```
Imagine_Art_Text2Video/
├── main.py              # FastAPI application
├── templates/           # HTML templates
│   ├── index.html
│   └── index3.html
├── env/                 # Virtual environment (not committed)
├── .gitignore          # Git ignore file
└── README.md           # This file
```

## License

This project is open source and available under the MIT License.

