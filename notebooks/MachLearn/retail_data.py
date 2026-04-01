import pandas as pd

sample_data = {
    "product_name": [
        "Basic T-Shirt", "Premium Hoodie", "Denim Jeans", "Running Shoes",
        "Leather Bag", "Sports Watch", "Sunglasses", "Wireless Earbuds",
        "Coffee Maker", "Smartphone Case", "Kitchen Mixer", "Office Chair"
    ],
    "price": [12.99, 49.99, 39.99, 89.99, 129.99, 199.99, 29.99, 79.99, 59.99, 15.99, 149.99, 119.99],
    "monthly_sales": [320, 120, 210, 180, 70, 40, 150, 95, 80, 275, 50, 65],
    "profit_margin": [0.22, 0.35, 0.28, 0.30, 0.40, 0.45, 0.25, 0.32, 0.33, 0.20, 0.38, 0.34],
    "customer_rating": [4.2, 4.7, 4.4, 4.5, 4.6, 4.8, 4.3, 4.4, 4.1, 4.0, 4.5, 4.6]
}
products = pd.DataFrame(sample_data)
products.to_csv("retail_products.csv", index=False)
print("Sample retail product data saved to 'retail_products.csv'.")