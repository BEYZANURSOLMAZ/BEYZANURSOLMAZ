from sqlalchemy.orm import Session
from app.books.models import Book
from app.books.schema import BookCreate,BookUpdate
from typing import List,Optional
#router httplerini burada işledim.
class BookService:#CRUD 

 def get_all(self,db: Session) -> List[Book]:#book listesi döndürecek
    return db.query(Book).all()#tablo sorgusu mesela
#routerstaki get books burayı call.

 def get_book(self,db: Session, book_id: int)-> Optional[Book]:#none de olur Book objesi
    return db.query(Book).filter(Book.id == book_id).first()
 #routersa delete-up burayı call.

 def create_book(self,db: Session, book_data: BookCreate)-> Book:#fonksiton dönüş tipi BOOK 
    db_book = Book(**book_data.model_dump())#routerdan gelen schema nesnesi oldu bookdata
    db.add(db_book)                        #Book ORM obj dönsün
    db.commit()
    db.refresh(db_book)
    return db_book

 def update_book(self,db: Session, book_id: int, book_data: BookUpdate)-> Optional[Book]:
    db_book =self.get_book(db, book_id)
    if not db_book:
        return None
    for key, value in book_data.model_dump(exclude_unset=True).items():

        setattr(db_book, key, value)
    db.commit()
    db.refresh(db_book)
    return db_book

 def delete(self,db: Session, book_id: int)-> bool:#boolean döndürsün başarı durumu DELETE
     db_book = self.get_book(db, book_id)
     if not db_book:
         return False
     db.delete(db_book)
     db.commit()
     return True 



book_service=BookService()#servis instancei 