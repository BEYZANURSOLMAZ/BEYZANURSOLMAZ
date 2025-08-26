from fastapi import FastAPI
from app.books.routers import router  # yukarıdaki routers.py içindeki router
from app.books.models import Base

from app.books.routers import router as books_router
from app.news.routers import router as news_router

from app.books import models as book_models
from app.news import models as news_models


from database import engine


#db tablolarını oluştur
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Library API")


app.include_router(books_router)#router connect
app.include_router(news_router)