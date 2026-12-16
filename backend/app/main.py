
from fastapi import FastAPI, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.database import engine, Base, get_db
from app.models import ItemRecord

app = FastAPI()

# Create tables if they do not already exist
Base.metadata.create_all(bind=engine)


# Validate incoming item data
class ItemCreate(BaseModel):
    name: str
    category: str
    type: str
    location: str


@app.get("/")
def home():
    return {"message": "Welcome to FindYourThings!"}


# Retrieve items from MySQL
@app.get("/items")
def get_items(db: Session = Depends(get_db)):

    items = db.query(ItemRecord).all()

    return [
        {
            "id": item.id,
            "name": item.name,
            "category": item.category,
            "type": item.type,
            "location": item.location
        }
        for item in items
    ]



from fastapi import FastAPI, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.database import engine, Base, get_db
from app.models import ItemRecord

app = FastAPI()

# Create tables if they do not already exist
Base.metadata.create_all(bind=engine)


# Validate incoming item data
class ItemCreate(BaseModel):
    name: str
    category: str
    type: str
    location: str


@app.get("/")
def home():
    return {"message": "Welcome to FindYourThings!"}


# Retrieve items from MySQL
@app.get("/items")
def get_items(db: Session = Depends(get_db)):

    items = db.query(ItemRecord).all()

    return [
        {
            "id": item.id,
            "name": item.name,
            "category": item.category,
            "type": item.type,
            "location": item.location
        }
        for item in items
    ]



# Save a new item in MySQL
@app.post("/items")
def create_item(item: ItemCreate, db: Session = Depends(get_db)):
    new_item = ItemRecord(
        name=item.name,
        category=item.category,
        type=item.type,
        location=item.location
    )

    db.add(new_item)
    db.commit()
    db.refresh(new_item)

    return {
        "message": "Item reported successfully!",
        "item": {
            "id": new_item.id,
            "name": new_item.name,
            "category": new_item.category,
            "type": new_item.type,
            "location": new_item.location
        }
    }


# Update an existing item
@app.put("/items/{item_id}")
def update_item(
    item_id: int,
    item: ItemCreate,
    db: Session = Depends(get_db)
):
    existing_item = db.query(ItemRecord).filter(
        ItemRecord.id == item_id
    ).first()

    if existing_item is None:
        raise HTTPException(status_code=404, detail="Item not found")

    existing_item.name = item.name
    existing_item.category = item.category
    existing_item.type = item.type
    existing_item.location = item.location

    db.commit()
    db.refresh(existing_item)

    return {
        "message": "Item updated successfully!",
        "id": existing_item.id
    }


# Delete an existing item
@app.delete("/items/{item_id}")
def delete_item(
    item_id: int,
    db: Session = Depends(get_db)
):
    existing_item = db.query(ItemRecord).filter(
        ItemRecord.id == item_id
    ).first()

    if existing_item is None:
        raise HTTPException(status_code=404, detail="Item not found")

    db.delete(existing_item)
    db.commit()

    return {
        "message": "Item deleted successfully!",
        "id": item_id
    }
