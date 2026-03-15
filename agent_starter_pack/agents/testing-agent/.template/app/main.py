from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import os

app = FastAPI()

# Assuming the script is run from the root of the agent directory
# Adjust the path if necessary
templates_path = os.path.join(os.path.dirname(__file__), "templates")
static_path = os.path.join(os.path.dirname(__file__), "static")

app.mount("/static", StaticFiles(directory=static_path), name="static")
templates = Jinja2Templates(directory=templates_path)


@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    # In a real application, you would fetch the bead statuses here
    beads = [
        {"id": "BT-001", "status": "In Progress", "status_class": "in-progress"},
        {"id": "BT-002", "status": "Completed", "status_class": "completed"},
        {"id": "BT-003", "status": "Pending", "status_class": "pending"},
        {"id": "BT-004", "status": "Failed", "status_class": "failed"},
    ]
    return templates.TemplateResponse("index.html", {"request": request, "beads": beads})

@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "ok"}
