from fastapi import FastAPI, Request, HTTPException, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.exceptions import HTTPException as StarletteHTTPException
from schemas import PostCreate, PostResponse 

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

# WEB ROUTES

@app.get("/", include_in_schema = False, name='home')
@app.get("/post", include_in_schema = False, name='post')
def home(request: Request):

    return templates.TemplateResponse(
        request,
        "home.html", 
        {"posts": posts, "title":"Home"},
        
        )

@app.get("/post/{post_id}", include_in_schema=False)
def post_page(request:Request ,post_id: int):

    for post in posts:
        title = post["title"][:50]
        if post.get("id") == post_id:

             return templates.TemplateResponse(
                    request,
                    "post.html", 
                    {"post": post, "title": title},

                   )

    raise HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail="post not found")

# API ROUTES

@app.get("/api/posts", response_model= list[PostResponse])
def get_post():

    return posts

## create posts 

@app.post("/api/posts",
        response_model= PostResponse,
        status_code= status.HTTP_201_CREATED
        
        )

def create_post(post : PostCreate):

    new_id = max(p["id"] for p in posts) + 1 if posts else 1

    new_post = {

        "id" : new_id,
        "author" : post.author,
        "title" : post.title,
        "content" : post.content,
        "date_posted" : "November 11 2026", 
    }

    posts.append(new_post)

    return new_post


@app.get("/api/posts/{post_id}", response_model= PostResponse)
def get_posts(post_id: int):      # int is type hint.

    for post in posts:

        if post.get("id") == post_id:

            return post

    raise HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail="post not found")

#Starlette HTTPException handler
@app.exception_handler(StarletteHTTPException)
def general_http_exception_handler( request: Request, exception: StarletteHTTPException):

    message = (

        exception.detail
        if exception.detail
        else "An error occured, please check your request and try again"
    )


    if request.url.path.startswith("/api"):
        return JSONResponse(
            status_code= exception.status_code,
            content={"detail":message}

        )

    return templates.TemplateResponse(

        request,
        "error.html",
        {
            "status_code": exception.status_code,
            "title": exception.status_code,
            "message": message
        },

        status_code= exception.status_code, #gonna get correct response code 
    )

#Request validation handler 

@app.exception_handler(RequestValidationError)
def validation_exception_handler(request: Request, exception: RequestValidationError):

    if request.url.path.startswith("/api"):
        return JSONResponse(
            status_code= status.HTTP_422_UNPROCESSABLE_CONTENT,
            content= {"detail": exception.errors()}
        )

    return templates.TemplateResponse(

        request, 
        "error.html", 
        {
            "status_code": status.HTTP_422_UNPROCESSABLE_CONTENT,
            "title" : status.HTTP_422_UNPROCESSABLE_CONTENT,
            "message" : "Invalid request, Please check your input and try again."
        },

        status_code= status.HTTP_422_UNPROCESSABLE_CONTENT,
    )