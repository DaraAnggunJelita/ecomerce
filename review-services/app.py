from flask import Flask, jsonify, request

app = Flask(__name__)

#Dummy data for reviews
reviews = [
    {"id": 1, "product_id": 101, "review": "Great product!", "rating": 5},
    {"id": 2, "product_id": 102, "review": "Not bad", "rating": 3},
    {"id": 3, "product_id": 103, "review": "Could be better", "rating": 2},
]
@app.route('/review', methods=['GET'])
def home():
    return jsonify({"message": "Welcome to the Review Service!"})

    #geet
@app.route('/reviews', methods=['GET'])
def get_reviews():
    return jsonify(reviews)

# get reviews by product id
# get review by review id
@app.route('/reviews/<int:review_id>', methods=['GET'])
def get_review_by_id(review_id):
    review = next((r for r in reviews if r['id'] == review_id), None)
    if review is None:
        return jsonify({"error": "Review not found"}), 404
    return jsonify(review)

@app.route('/reviews/product/<int:product_id>', methods=['GET'])
def get_reviews_by_product(product_id):
    product_reviews = [r for r in reviews if r['product_id'] == product_id]
    if not product_reviews:
        return jsonify({"error": "No reviews found for this product"}), 404
    return jsonify(product_reviews)

#tambah review

@app.route('/reviews', methods=['POST'])
def create_review():
    
    data = request.get_json() or {}
    required_fields = ['product_id', 'review', 'rating']
    mising = [f for f in required_fields if f not in data]
    if mising:
        return jsonify({"error": f"Missing fields: {', '.join(mising)}"}), 400
    new_review = {
        "id": len(reviews) + 1,
        "product_id": data['product_id'],
        "review": data['review'],
        "rating": data['rating']
    }
    reviews.append(new_review)
    return jsonify(new_review), 201

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5002)