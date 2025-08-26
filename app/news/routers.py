from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.news.models import News
from app.news.schema import NewsCreate, NewsUpdate, NewsResponse
from database import get_db
from app.news.service import news_service


router = APIRouter(
    prefix="/news",
    tags=["News"]  # Swagger’da ayrı grup olarak görünmesi için
)

@router.get("/", response_model=List[NewsResponse])
def get_news(db: Session = Depends(get_db)):
    try:
        return news_service.get_all(db)
    except Exception:
        raise HTTPException(status_code=500, detail="Database connection failed")

@router.post("/", response_model=NewsResponse)
def create_news(news: NewsCreate, db: Session = Depends(get_db)):
     try:
         return news_service.create(db, news)
     except Exception:
         raise HTTPException(status_code=500, detail="Database connection failed")

    #    return news_service.create(db, news)


@router.get("/{news_id}", response_model=NewsResponse)
def get_news_by_id(news_id: int, db: Session = Depends(get_db)):
    news = news_service.get_by_id(db, news_id)
    if not news:
        raise HTTPException(status_code=404, detail="News not found")
    return news

@router.put("/{news_id}", response_model=NewsResponse)
def update_news(news_id: int, news_update: NewsUpdate, db: Session = Depends(get_db)):
    news = news_service.update(db, news_id, news_update)
    if not news:
        raise HTTPException(status_code=404, detail="News not found")
    return news

@router.delete("/{news_id}")
def delete_news(news_id: int, db: Session = Depends(get_db)):
    if not news_service.delete(db, news_id):
        raise HTTPException(status_code=404, detail="News not found")
    return {"message": "News deleted successfully"}
