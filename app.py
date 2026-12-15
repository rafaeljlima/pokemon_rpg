from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
import uvicorn


BASE_DIR = Path(__file__).resolve().parent

app = FastAPI()

for folder in ("css", "js", "assets", "images", "static"):
    target_dir = BASE_DIR / folder
    if target_dir.exists() and target_dir.is_dir():
        app.mount(f"/{folder}", StaticFiles(directory=target_dir), name=folder)


@app.get("/")
def index():
    return FileResponse(BASE_DIR / "index.html")


@app.get("/favicon.ico")
def favicon():
    icon_path = BASE_DIR / "favicon.ico"
    if icon_path.exists():
        return FileResponse(icon_path)
    return FileResponse(BASE_DIR / "index.html")


if __name__ == "__main__":
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)