from fastapi import FastAPI , Depends
from sqlalchemy.orm import Session
from database import session ,engine
import database_model
from model import Book

app = FastAPI()

database_model.Base.metadata.create_all(bind = engine)

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()

@app.post('/add_book')
def add_book(book : Book,db:Session = Depends(get_db)):
    new_book = database_model.BookDB(**book.model_dump())
    db.add(new_book)
    db.commit()
    return new_book 


@app.get('/')
def get_books_data(db:Session = Depends(get_db)):
    books = db.query(database_model.BookDB).all()
    return books
 

@app.get('/book/{id}')
def get_books_data(id : int,db:Session = Depends(get_db)):
    book = db.query(database_model.BookDB).filter(database_model.BookDB.id == id).first()
    if book:
        return book
    return "book not found"


@app.put('/update/{id}')
def update_book(id:int,book:Book,db:Session = Depends(get_db)):
    updated_book = db.query(database_model.BookDB).filter(database_model.BookDB.id == id).first()
    if updated_book :
        updated_book.title = book.title
        updated_book.author = book.author
        updated_book.description = book.description
        updated_book.price = book.price
        db.commit()
    return update_book


@app.delete('/delete/{id}')
def delete_book(id:int,db:Session = Depends(get_db)):
    db.query(database_model.BookDB).filter(database_model.BookDB.id ==id).delete()
    db.commit()
    return " book deleted"
    
        


