from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware

from app.schemas import QueryRequest
from app.llm import extract_keywords
from app.video_matcher import get_video_sequence

app = FastAPI()

# Allow React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount(
    "/videos",
    StaticFiles(directory=str(Path(__file__).parent / "static" / "videos")),
    name="videos",
)

@app.post("/translate")

def translate(req:QueryRequest):

    keywords=extract_keywords(req.text)

    videos=get_video_sequence(keywords)

    return {
        "keywords":keywords,
        "videos":videos
    }