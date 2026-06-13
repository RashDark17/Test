from fastapi import FastAPI
import uvicorn

App = FastAPI()

Book_Management = {
{
    'BookID' : '20AQR-301',
    'Title'  : 'Secrets of Paris and Its Beyond',
    'Author' : 'Quail Bigwhack',
    'Price'  :  499
},
{
    'BookID' : '21QWD-719',
    'Title'  : 'How I conquered the World using my Non-existent Legs',
    'Author' : 'MayBach Sikeywo',
    'Price'  :  799
},
{
    'BookID' : '34ZLK-777',
    'Title'  : 'We will Never Know the Name we All Wanted to Know',
    'Author' : 'Bil ChainsField',
    'Price'  :  239
},
    {
    'BookID' : '91AYG-677',
    'Title'  : 'Who is There!?',
    'Author' : 'Agatha Merlin Rohl',
    'Price'  :  1999
}
}
@App.get('/books')
def getBookFacts():
    return Book_Management

@App.get('/books/{ID}')
def getBooks(BookID:object):
    if 'ID' == BookID:
        return BookID

@App.post('/books')
def postBooks():
    data = 

@App.put('/books/{ID}')
def updateBooks():

@App.delete('books/{ID}')
def deleteBooks():