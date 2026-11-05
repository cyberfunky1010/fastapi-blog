from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

app = FastAPI()

template = Jinja2Templates(directory=".")

posts = [
    {
    "name": "aquib",
    "mobile" : "6206879258",
    "country" : "India",
    },
    
    {
    "name": "unkown",
    "mobile" : "xxxxxxxxxx",
    "country" : "Antarctica",
    },

]

@app.get("/")
@app.get("/post")

def home(request:Request):

    return template.TemplateResponse(
        request,
        "home1.html",
        { "posts": posts, "title": "Heaven" }
    )