from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from datetime import datetime

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

tasks = []

@app.get("/", response_class=HTMLResponse)
def home(request: Request, filter: str = None):
    filtered_tasks = tasks
    if filter:
        filtered_tasks = [t for t in tasks if filter.lower() in t["title"].lower() or filter.lower() in t["category"].lower()]
    return templates.TemplateResponse("index.html", {"request": request, "tasks": filtered_tasks})

@app.post("/add")
def add_task(title: str = Form(...), category: str = Form(...)):
    tasks.append({"id": len(tasks), "title": title, "category": category, "completed": False, "created": datetime.now().strftime("%Y-%m-%d %H:%M")})
    return RedirectResponse("/", status_code=303)

@app.get("/toggle/{task_id}")
def toggle_task(task_id: int):
    if 0 <= task_id < len(tasks):
        tasks[task_id]["completed"] = not tasks[task_id]["completed"]
    return RedirectResponse("/", status_code=303)

@app.get("/delete/{task_id}")
def delete_task(task_id: int):
    if 0 <= task_id < len(tasks):
        tasks.pop(task_id)
        for i, task in enumerate(tasks):
            task["id"] = i
    return RedirectResponse("/", status_code=303)

@app.post("/edit/{task_id}")
def edit_task(task_id: int, title: str = Form(...), category: str = Form(...)):
    if 0 <= task_id < len(tasks):
        tasks[task_id]["title"] = title
        tasks[task_id]["category"] = category
    return RedirectResponse("/", status_code=303)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8002)