from fastapi import FastAPI,HTTPExceptions
from pydantic import BaseModel
from typing import Optional
from Productmodels import Product_Management
import uvicorn

App2 = FastAPI()

class Product(BaseModel):
    ProductID : str
    ProductName : str
    Category : str
    Price : int
    
class ProductUpdate(BaseModel):
    ProductID: Optional[str] 
    ProductName: Optional[str]
    Category: Optional[str] 
    Price: Optional[int] 


@App2.get('/product')
def getproductFacts():
    return Product_Management

@App2.get('/product/{ID}')
def getproducts(ProductID:str):
    if 'ID' == ProductID:
        return ProductID

@App2.post('/product')
def postProduct(Product):
    data = Product.dict()
    prd_post = Product.create(data)
    if error:
        return('Product details not added.')

@App2.put('/product/{ID}')
def updateProducts(ProductID:str, Pr :ProductUpdate):
    data = Product.dict()
    prd_put = Product.update(data)
    if error:
        return('Product Details not updated')

@App2.patch('/product/{ID}')
def patchProducts(ProductID:str, Product :ProductUpdate):
    data = Product.dict()
    prd_patch = Product.patch(data)
    if error:
        return('Product Details not updated')

@App2.delete('/product/{ID}')
def deleteProducts(ProductID:str):
    prd_del = Product.delete(ProductID)
    if error:
        return("Product Details not deleted")
