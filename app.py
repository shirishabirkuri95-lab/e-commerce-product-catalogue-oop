# Day 14 Task 2 - API Engine with Flask REST
# E-commerce Product Catalogue
# Author: Shirisha Birkuri

from flask import Flask, request, jsonify
import json
import os
import time

app = Flask(__name__)

# Load products from JSON if exists, else sample data
DATA_FILE = "data/products.json"

def load_products():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE) as f:
            return json.load(f)
    return [
        {"id": 1, "name": "Electronics Product 1", "category": "Electronics", "brand": "Samsung", "price": 999, "stock": 10, "rating": 4.5},
        {"id": 2, "name": "Books Product 2", "category": "Books", "brand": "Penguin", "price": 299, "stock": 50, "rating": 4.8},
        {"id": 3, "name": "Fashion Product 3", "category": "Fashion", "brand": "Nike", "price": 1499, "stock": 0, "rating": 4.2}
    ]

products = load_products()

# 1. GET - All Products
@app.route('/products', methods=['GET'])
def get_products():
    start = time.time()
    # Query Filter: ?category=Electronics
    category = request.args.get('category')
    result = products
    if category:
        result = [p for p in products if p['category'].lower() == category.lower()]
    print(f"GET /products Time: {round(time.time()-start, 4)} sec")
    return jsonify({"count": len(result), "products": result}), 200

# 2. GET - Single Product by ID
@app.route('/products/<int:pid>', methods=['GET'])
def get_product(pid):
    for p in products:
        if p['id'] == pid:
            return jsonify(p), 200
    # Error Handling - Not Found
    return jsonify({"error": "Product not found", "id": pid}), 404

# 3. POST - Add New Product with Raw JSON
@app.route('/products', methods=['POST'])
def add_product():
    try:
        data = request.get_json(force=True)
    except Exception:
        return jsonify({"error": "Invalid JSON - Send raw JSON payload"}), 400

    # Input Checks
    required = ["name", "category", "brand", "price", "stock", "rating"]
    for field in required:
        if field not in data:
            return jsonify({"error": f"Missing field: {field}"}), 400

    if data["price"] < 0 or data["stock"] < 0:
        return jsonify({"error": "Price / Stock cannot be negative"}), 400

    # Edge Case - Duplicate ID
    new_id = data.get("id", len(products) + 1)
    for p in products:
        if p["id"] == new_id:
            return jsonify({"error": "ID already exists"}), 400

    new_product = {
        "id": new_id,
        "name": data["name"],
        "category": data["category"],
        "brand": data["brand"],
        "price": data["price"],
        "stock": data["stock"],
        "rating": data["rating"]
    }
    products.append(new_product)

    # Save to file
    os.makedirs("data", exist_ok=True)
    with open(DATA_FILE, "w") as f:
        json.dump(products, f, indent=2)

    return jsonify({"message": "Product added successfully", "product": new_product}), 201

# 4. Home Route
@app.route('/', methods=['GET'])
def home():
    return jsonify({
        "message": "E-commerce Product Catalogue API - Day 14",
        "author": "Shirisha Birkuri",
        "routes": ["GET /products", "GET /products/<id>", "POST /products"]
    }), 200

# Error Handling - Wrong Route
@app.errorhandler(404)
def not_found(e):
    return jsonify({"error": "Route not found"}), 404

if __name__ == '__main__':
    app.run(debug=True, port=5000)
