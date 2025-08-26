from fastapi import APIRouter,Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.books.models import Book # SQLAlchemy modelleri
from app.books.schema import BookCreate, BookUpdate, BookResponse
from database import get_db  # Veritabanı oturumu
from app.books.service import book_service


router=APIRouter() #dış dünya modu



@router.get("/books")
def get_books(db: Session = Depends(get_db)):
    try:
        return book_service.get_all(db)
    except Exception:
        # DB yoksa dummy veri dönebilir veya 500 hatası
        return [
            {"id": 1, "title": "Test Book 1", "author": "Author 1", "year": 2025}
        ]

@router.post("/books/", response_model=BookResponse, tags=["books"])
def create_book(book: BookCreate, db: Session = Depends(get_db)):
   try: 
   
       return book_service.create_book(db,book)
   #return services.create_book(db=db, book=book)
   except Exception:
       raise HTTPException(status_code=500, detail="Database connection failed")#http importu ile status code 500
   

@router.get("/books/", response_model=List[BookResponse], tags=["books"])
def get_books(db: Session = Depends(get_db)):
    return book_service.get_all(db)
    #return db.query(Book).all()

@router.put("/books/{book_id}", response_model=BookResponse, tags=["books"])
def update_book(book_id: int, book_update: BookUpdate, db: Session = Depends(get_db)):
                            #book:BookSchema idi sadece
    #db_book = db.query(Book).filter(Book.id == book_id).first()
    #if not db_book
    book=book_service.update_book(db,book_id,book_update)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    
    # for key, value in book.dict(exclude_unset=True, exclude={"id"}).items():
    #     setattr(db_book, key, value)
    # db.commit()
    # db.refresh(db_book)
    return book

@router.delete("/books/{book_id}", tags=["books"])
def delete_book(book_id: int, db: Session = Depends(get_db)):
    # db_book = db.query(Book).filter(Book.id == book_id).first() #dbdeki kitabı arama yapacaktık.Eskisinde çoğu adım routerda yapılıyordu şimdi serviceden alacağız.
    #if not db_book:
    if not book_service.delete(db,book_id): #separation of concernsden bak 
        #delete servisten geldi.db alchemy session depends yani.id zaten girildi.
        raise HTTPException(status_code=404, detail="Book not found")
    # db.delete(db_book)
    # db.commit() Eski koddan parça.ORM işlemleri vardı.
    return {"message": "Book deleted successfully"}

