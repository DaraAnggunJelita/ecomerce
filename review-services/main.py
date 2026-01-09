from fastapi import FastAPI
from pydantic import BaseModel
from database import reviews_collection

app = FastAPI()

class Review(BaseModel):
    product_id: int
    review: str
    rating: int

@app.post("/review")
def create_review(review: Review):
    reviews_collection.insert_one(review.dict())
    return {
        "success": True,
        "message": "Review created successfully"
    }

@app.get("/reviews")
def get_reviews():
    return {
        "success": True,
        "data": list(reviews_collection.find({}, {"_id": 0}))
    }

@app.get("/reviews/{product_id}")
def get_reviews_by_product(product_id: int):
    return {
        "success": True,
        "data": list(reviews_collection.find(
            {"product_id": product_id}, {"_id": 0}
        ))
    }