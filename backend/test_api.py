#!/usr/bin/env python
"""
Test script for NewShare API
"""

import requests
import json

# API base URL
BASE_URL = "http://localhost:8000/api"

def test_api():
    """Test the API endpoints"""
    print("🧪 Testing NewShare API...")
    print("=" * 50)
    
    # Test 1: Get products
    print("\n1️⃣ Testing GET /api/products/")
    try:
        response = requests.get(f"{BASE_URL}/products/")
        if response.status_code == 200:
            products = response.json()
            print(f"✅ Success! Found {len(products)} products")
            if products:
                print(f"   First product: {products[0]['name']}")
        else:
            print(f"❌ Failed with status {response.status_code}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # Test 2: Search products
    print("\n2️⃣ Testing GET /api/products/search/")
    try:
        response = requests.get(f"{BASE_URL}/products/search/?q=قميص")
        if response.status_code == 200:
            products = response.json()
            print(f"✅ Search successful! Found {len(products)} products")
        else:
            print(f"❌ Search failed with status {response.status_code}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # Test 3: Login
    print("\n3️⃣ Testing POST /api/auth/login/")
    login_data = {
        "username": "admin",
        "password": "admin123"
    }
    try:
        response = requests.post(f"{BASE_URL}/auth/login/", json=login_data)
        if response.status_code == 200:
            data = response.json()
            token = data.get('token')
            print(f"✅ Login successful! Token: {token[:20]}...")
            
            # Test 4: Get admin stats
            print("\n4️⃣ Testing GET /api/admin/stats/")
            headers = {"Authorization": f"Token {token}"}
            response = requests.get(f"{BASE_URL}/admin/stats/", headers=headers)
            if response.status_code == 200:
                stats = response.json()
                print(f"✅ Admin stats: {stats}")
            else:
                print(f"❌ Admin stats failed with status {response.status_code}")
                
        else:
            print(f"❌ Login failed with status {response.status_code}")
            print(f"   Response: {response.text}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # Test 5: Create order
    print("\n5️⃣ Testing POST /api/orders/")
    order_data = {
        "customer_name": "أحمد محمد",
        "phone_number": "01234567890",
        "address": "القاهرة، مصر",
        "total_price": 300.00,
        "items": [
            {
                "product_name": "قميص أزرق",
                "product_price": 150.00,
                "product_image": "https://example.com/image.jpg",
                "size": "L",
                "quantity": 2
            }
        ]
    }
    try:
        response = requests.post(f"{BASE_URL}/orders/", json=order_data)
        if response.status_code == 201:
            order = response.json()
            print(f"✅ Order created successfully! Order ID: {order['id']}")
        else:
            print(f"❌ Order creation failed with status {response.status_code}")
            print(f"   Response: {response.text}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print("\n" + "=" * 50)
    print("🎉 API testing complete!")

if __name__ == "__main__":
    test_api()
