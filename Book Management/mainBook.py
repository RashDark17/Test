from fastapi import FastAPI,HTTPExceptions
from pydantic import BaseModel
from typing import Optional
from Bookmodels import Book_Management
import uvicorn

App = FastAPI()

class Book(BaseModel):
    BookID : str
    Title : str
    Author : str
    Price : int
    
class BookUpdate(BaseModel):
    BookID: Optional[str] 
    Title: Optional[str]
    Author: Optional[str] 
    Price: Optional[int] 


@App.get('/books')
def getBookFacts():
    return Book_Management

@App.get('/books/{ID}')
def getBooks(BookID:str):
    if 'ID' == BookID:
        return BookID

@App.post('/books')
def postBooks(Books):
    data = Books.dict()
    book_post = Book.create(data)
    if error:
        return('Details not added.')

@App.put('/books/{ID}')
def updateBooks(BookID:str, Books :BookUpdate):
    data = Books.dict()
    book_put = Book.update(data)
    if error:
        return('Details not updated')

@App.delete('/books/{ID}')
def deleteBooks(BookID:str):
    book_del = Book.delete(BookID)
    if error:
        return("Details not deleted")
