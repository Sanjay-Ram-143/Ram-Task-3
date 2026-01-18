from flask import Flask, jsonify, request, render_template

app = Flask(__name__)

# Product database
products = [
    {"id": 1, "name": "Smart Watch", "price": 299.99, "brand": "TechPro", "category": "Electronics"},
    {"id": 2, "name": "Wireless Earbuds", "price": 149.99, "brand": "SoundMax", "category": "Electronics"},
    {"id": 3, "name": "Laptop Bag", "price": 49.99, "brand": "CarryAll", "category": "Accessories"},
    {"id": 4, "name": "USB-C Cable", "price": 19.99, "brand": "ConnectPlus", "category": "Accessories"},
    {"id": 5, "name": "Bluetooth Speaker", "price": 89.99, "brand": "SoundMax", "category": "Electronics"}
]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/products', methods=['GET'])
def get_all_products():
    return jsonify({"products": products, "count": len(products)}), 200

@app.route('/api/products/<int:product_id>', methods=['GET'])
def get_product_by_id(product_id):
    product = next((p for p in products if p['id'] == product_id), None)
    if product:
        return jsonify(product), 200
    return jsonify({"error": "Product not found"}), 404

@app.route('/api/products', methods=['POST'])
def add_product():
    data = request.get_json()
    new_id = max(p['id'] for p in products) + 1
    new_product = {
        "id": new_id,
        "name": data['name'],
        "price": float(data['price']),
        "brand": data['brand'],
        "category": data['category']
    }
    products.append(new_product)
    return jsonify({
        "message": "Product added successfully",
        "product": new_product
    }), 201

@app.route('/api/products/category/<category>', methods=['GET'])
def filter_by_category(category):
    filtered = [p for p in products if p['category'].lower() == category.lower()]
    return jsonify({"products": filtered, "count": len(filtered)}), 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)