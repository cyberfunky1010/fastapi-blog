from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory = "templates")

posts: list[dict] = [

    {
        "id":1,
        "author": "J.K Rowling",
        "title": "Harry Potter",
        "content": "story about Harry Potter",
        "date_posted": "Oct 21, 2026",
    },

    {
        "id":2,
        "author": "Jane doe",
        "title": "Python is greate for web development",
        "content": "Python is greate for ai/ml and web development",
        "date_posted": "April 21, 2025",
    },

]

@app.get("/", include_in_schema = False, name='home')
@app.get("/post", include_in_schema = False, name='post')
def home(request: Request):

    return templates.TemplateResponse(
        request,
        "home.html", 
        {"posts": posts, "title":"Home"},
        
        )

@app.get("/api/posts")
def get_post():

    return posts