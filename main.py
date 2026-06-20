
from asyncio.windows_events import NULL
from typing import Optional
from urllib import response
from fastapi import Body, FastAPI, Response , status , HTTPException
from fastapi.exception_handlers import http_exception_handler
from httpx import post
from pydantic import BaseModel
from random import randrange

app=FastAPI()
class Post(BaseModel):
    title: str
    content: str
    published: bool =True
    rating: Optional[int] =None

my_posts=[{"title":"title of post1","content":"content of post1","id":1},{"title":"favorite foods","content":"i like pizza","id":2}]

def find_post(id):
    for i in my_posts:
        if i["id"]==id:
            return i
def find_post_index(id):
    for i,p in  enumerate(my_posts):
        if p["id"]==id:
            return i

@app.get("/")
async def root():
    return {"message": "Hello World"}
@app.get("/posts")
def get_post():
    return{"data":my_posts}

@app.post("/posts", status_code=status.HTTP_201_CREATED)
def create_posts(post: Post):
    post_dict=post.dict()
    post_dict['id']=randrange(0,1000000)
    my_posts.append(post_dict)
    return{"data":post_dict}

@app.get("/posts/{id}")
def get_post(id:int):
    post = find_post(id)
    if not post:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND,
                             detail=f"post with id: {id} was not found")
    
    return {"post_details":post}

@app.delete("/posts/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id : int):
    index=find_post_index(id)
    if index==None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id: {id} was not found")
    my_posts.pop(index)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
        
@app.put("/posts/{id}")
def update_the_post(id : int , post :Post ):
    index=find_post_index(id)
    if index==None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"post with id: {id} was not found")
    post_dict=post.dict()
    post_dict["id"]=id
    my_posts[index]=post_dict
    return {"data":post_dict}
