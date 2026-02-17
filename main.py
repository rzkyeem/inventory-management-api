from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models, database

app = FastAPI(
    title="Inventory Management API", 
    description="A professional backend system for tracking items and expenses"
)


models.Base.metadata.create_all(bind=database.engine)

@app.get("/")
def home():
    return {"status": "online", "message": "API is running smoothly"}


@app.post("/items/", status_code=201)
def create_item(name: str, price: int, category: str, db: Session = Depends(database.get_db)):
    new_item = models.Item(name=name, price=price, category=category)
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    return {"message": "Item created successfully", "data": new_item}


@app.get("/items/")
def get_items(db: Session = Depends(database.get_db)):
    items = db.query(models.Item).all()
    return items


@app.delete("/items/{item_id}")
def delete_item(item_id: int, db: Session = Depends(database.get_db)):
    item = db.query(models.Item).filter(models.Item.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    
    db.delete(item)
    db.commit()
    return {"message": f"Item with ID {item_id} has been deleted"}