from fastapi import FastAPI
from app.routes import auth_routes, blog_routes
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI()

app.include_router(auth_routes.router, prefix="/auth", tags=["Auth"])
app.include_router(blog_routes.router, prefix="/blog", tags=["Blog"])