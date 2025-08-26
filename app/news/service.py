from sqlalchemy.orm import Session
from app.news.models import News
from app.news.schema import NewsCreate, NewsUpdate
from typing import List, Optional

class NewsService:  # CRUD
    def get_all(self, db: Session) -> List[News]:  # news listesi döndürecek
        return db.query(News).all()  # tablo sorgusu
    
    def get_by_id(self, db: Session, news_id: int) -> Optional[News]:  # none de olur News objesi
        return db.query(News).filter(News.id == news_id).first()
    
    def create(self, db: Session, news_data: NewsCreate) -> News:  # fonksiyon dönüş tipi NEWS
        db_news = News(**news_data.model_dump())  # routerdan gelen schema nesnesi oldu newsdata
        db.add(db_news)                          # News ORM obj dönsün
        db.commit()
        db.refresh(db_news)
        return db_news
    
    def update(self, db: Session, news_id: int, news_data: NewsUpdate) -> Optional[News]:
        db_news = self.get_by_id(db, news_id)
        if not db_news:
            return None
        for key, value in news_data.model_dump(exclude_unset=True).items():
            setattr(db_news, key, value)
        db.commit()
        db.refresh(db_news)
        return db_news
    
    def delete(self, db: Session, news_id: int) -> bool:  # boolean döndürsün başarı durumu
        db_news = self.get_by_id(db, news_id)
        if not db_news:
            return False
        db.delete(db_news)
        db.commit()
        return True

news_service = NewsService()  # servis instance'i