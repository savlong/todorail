from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

todos = []

templates = Jinja2Templates(directory="templates")

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"todos": todos}
    )

@app.post("/add")
async def add(todo: str = Form(...)):
    todos.append(todo)
    return RedirectResponse("/", status_code=303)

@app.get("/delete/{id}")
async def delete(id: int):
    todos.pop(id)
    return RedirectResponse("/", status_code=303)