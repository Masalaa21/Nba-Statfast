#ALWAYS MAKE SURE THE MYENV IS ENABLED
from fastapi import FastAPI, Response,status, HTTPException
from fastapi.params import Body
from pydantic import BaseModel
from typing import Optional
from random import randrange

app = FastAPI()

class Post(BaseModel):
    title: str
    content: str
    published: bool = True
    rating: Optional[int] = None

my_posts = [{"title": "title of post 1", "content": "content of post 1", "id": 1}, ]


@app.get("/") #SLASH is to specify which part of the website will show this message
async def root():
    return {"message": "LEBRON JAMES!"}

@app.get("/posts")
def get_posts ():
    return {"data": my_posts}

def find_post(id):
    for p in my_posts:
        if p['id'] == id:
            return p

@app.post("/createposts", status_code= status.HTTP_201_CREATED)
def create_posts(new_post: Post):
    post_dict =  new_post.dict()
    post_dict['id'] = randrange(0, 10000000)
    my_posts.append(post_dict)
    return {"Data": post_dict}

#To get the individual post
@app.get("/posts/{id}")
def get_posts(id: int, responce: Response):
    post = find_post(id)
    #In case the webpage doesn't exists =
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail =f"post with id: {id} was not found")
    #if not post:
        #responce.status_code = status.HTTP_404_NOT_FOUND
        #return {'message': f"POST WAS NOT FOUND"}
    return{"post_detail": post}


