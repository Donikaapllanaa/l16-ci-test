"""Club app (Python Basic style stand-in, Hacking course Lesson 14). FAKE DATA ONLY.
Installed about a year ago and never updated: the versions in the venv are old on purpose."""
from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
from jinja2 import Environment, FileSystemLoader, select_autoescape
from pathlib import Path

from app.rules import clean_name, valid_people

env = Environment(loader=FileSystemLoader(Path(__file__).parent.parent / "templates"),
                  autoescape=select_autoescape(["html"]))
app = FastAPI(title="Club app")
SIGNUPS = []

def render(name: str, **ctx) -> str:
    return env.get_template(name).render(**ctx)

@app.get("/", response_class=HTMLResponse)
def home():
    return render("home.html", signups=SIGNUPS)

@app.post("/signup", response_class=HTMLResponse)
def signup(name: str = Form(...), people: int = Form(...)):
    if not valid_people(people):
        return HTMLResponse("<p>People must be 1 to 10.</p>", status_code=400)
    SIGNUPS.append((clean_name(name), people))
    return render("home.html", signups=SIGNUPS)
