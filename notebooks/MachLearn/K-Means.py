import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# Sample retail product data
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
# Build a DataFrame
products = pd.DataFrame(sample_data)
# Choose numeric features for clustering
features = ["price", "monthly_sales", "profit_margin", "customer_rating"]
X = products[features]
# Standardize feature scales before K-Means
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
# Fit K-Means and assign clusters
n_clusters = 3
kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
products["cluster"] = kmeans.fit_predict(X_scaled)
# Print results
print("Retail products grouped by K-Means cluster:\n")
print(products.sort_values("cluster").to_string(index=False))
# Optional: show cluster centers in original feature scale
centers = scaler.inverse_transform(kmeans.cluster_centers_)
center_df = pd.DataFrame(centers, columns=features)
center_df.index.name = "cluster"
print("\nCluster centers (approximate original scale):")
print(center_df.round(2).to_string())
