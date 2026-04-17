from fastapi import FastAPI, BackgroundTasks
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import uuid, time

app = FastAPI()

capture_store = {}

def process_capture(capture_id: str):
    capture_store[capture_id]["status"] = "capturing"
    time.sleep(5)
    capture_store[capture_id]["status"] = "Image captured"
    capture_store[capture_id]["image_url"] = f"/images/{capture_id}.jpg"

@app.get("/")
def serve_ui():
    return FileResponse("index.html")

@app.post("/capture")
def start_capture(background_tasks: BackgroundTasks):
    capture_id = str(uuid.uuid4())
    capture_store[capture_id] = {"status": "capturing..."}
    background_tasks.add_task(process_capture, capture_id)
    return {"capture_id": capture_id, "status": "capturing..."}

@app.get("/capture/status/{capture_id}")
def get_status(capture_id: str):
    if capture_id not in capture_store:
        return {"error": "Invalid capture ID"}
    return {"capture_id": capture_id, **capture_store[capture_id]}