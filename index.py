# app.py — Run with: pip install fastapi uvicorn yt-dlp && uvicorn app:app --host 0.0.0.0 --port 8000
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
import yt_dlp

app = FastAPI(title="ReelVault Python Extractor API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def health():
    return {"status": "ok", "service": "ReelVault Extractor"}

@app.get("/api/extract")
def extract_media(url: str = Query(..., description="Facebook or Instagram Reel URL")):
    ydl_opts = {
        "quiet": True,
        "no_warnings": True,
        "format": "best[ext=mp4]/best",
        "noplaylist": True,
    }
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            video_url = info.get("url")
            if not video_url and info.get("formats"):
                mp4s = [f for f in info["formats"] if f.get("ext") == "mp4" and f.get("url")]
                if mp4s:
                    video_url = mp4s[-1]["url"]
            if not video_url:
                raise HTTPException(status_code=404, detail="No playable MP4 stream found")
            return {
                "title": info.get("title", "Social Reel"),
                "thumbnail": info.get("thumbnail"),
                "duration": info.get("duration"),
                "video_url": video_url,
            }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
      
          

  
        
