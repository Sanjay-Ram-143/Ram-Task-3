import requests
import json

BASE_URL = "http://127.0.0.1:5000/api"

def print_json(data):
    """Pretty print JSON data"""
    print(json.dumps(data, indent=2))
    print("\n" + "="*60 + "\n")

def display_all_products():
    """Task 1: Display all products"""
    print("📋 DISPLAYING ALL PRODUCTS")
    print("="*60)
    response = requests.get(f"{BASE_URL}/products")
    data = response.json()
    print_json(data)

def get_product_by_id(product_id):
    """Task 2: Get product details by ID"""
    print(f"🔍 FETCHING PRODUCT DETAILS (ID: {product_id})")
    print("="*60)
    response = requests.get(f"{BASE_URL}/products/{product_id}")
    data = response.json()
    print_json(data)

def add_new_product(name, price, brand, category):
    """Task 3: Add a new product"""
    print("➕ ADDING NEW PRODUCT")
    print("="*60)
    new_product = {
        "name": name,
        "price": price,
        "brand": brand,
        "category": category
    }
    response = requests.post(f"{BASE_URL}/products", json=new_product)
    data = response.json()
    print_json(data)

def filter_by_category(category):
    """Task 4: Filter products by category"""
    print(f"🏷️  FILTERING BY CATEGORY: {category}")
    print("="*60)
    response = requests.get(f"{BASE_URL}/products/category/{category}")
    data = response.json()
    print_json(data)

def main():
    print("\n" + "🛍️  PRODUCT MANAGEMENT API CLIENT".center(60))
    print("="*60 + "\n")
    
    try:
        # Task 1: Display all products
        display_all_products()
        
        # Task 2: Fetch Smart Watch details (ID: 1)
        get_product_by_id(1)
        
        # Task 3: Add a new product
        add_new_product(
            name="Gaming Mouse",
            price=79.99,
            brand="GamerPro",
            category="Accessories"
        )
        
        # Task 4: Filter by category - Electronics
        filter_by_category("Electronics")
        
        # Task 4: Filter by category - Accessories
        filter_by_category("Accessories")
        
        print("✅ All API tests completed successfully!")
        
    except requests.exceptions.ConnectionError:
        print("❌ Error: Could not connect to the Flask server.")
        print("Please make sure the Flask server is running on http://127.0.0.1:5000")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()