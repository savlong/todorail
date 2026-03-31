import os
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import DeclarativeBase, Session

DATABASE_URL = os.environ["DATABASE_URL"]

engine = create_engine(DATABASE_URL)

class Base(DeclarativeBase):
    pass

class Todo(Base):
    __tablename__ = "todos"
    id = Column(Integer, primary_key=True, index=True)
    text = Column(String, nullable=False)

Base.metadata.create_all(engine)

app = FastAPI()
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    with Session(engine) as session:
        todos = session.query(Todo).all()
    return templates.TemplateResponse(request=request, name="index.html", context={"todos": todos})

@app.post("/add")
async def add(todo: str = Form(...)):
    with Session(engine) as session:
        session.add(Todo(text=todo))
        session.commit()
    return RedirectResponse("/", status_code=303)

@app.get("/delete/{id}")
async def delete(id: int):
    with Session(engine) as session:
        todo = session.get(Todo, id)
        if todo:
            session.delete(todo)
            session.commit()
    return RedirectResponse("/", status_code=303)
