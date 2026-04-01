import pandas as pd

# Function for web scraping
def web_scraping():
    # Simulate web scraping process
    online_data = {
        'transaction_id': [101, 102, 103],
        'product_id': ['P001', 'P002', 'P003'],
        'quantity_sold': [2, 1, 3],
        'price_per_unit': [10.99, 20.99, 15.99],
        'customer_name': ['Alice', 'Bob', 'Charlie'],
        'purchase_date': ['2022-01-01', '2022-01-02', '2022-01-03']
    }
    online_df = pd.DataFrame(online_data)
    return online_df
    
# Function for database query
def database_query():
    # Simulate database query process
    offline_data = {
        'transaction_id': [201, 202, 203],
        'product_id': ['P004', 'P005', 'P006'],
        'quantity_sold': [1, 2, 1],
        'price_per_unit': [12.99, 18.99, 9.99],
        'customer_name': ['David', 'Emma', 'Frank'],
        'purchase_date': ['2022-01-04', '2022-01-05', '2022-01-06']
    }
    offline_df = pd.DataFrame(offline_data)
    return offline_df

# Function for API integration
def api_integration():
    # Simulate API integration process
    api_data = {
        'transaction_id': [301, 302, 303],
        'product_id': ['P007', 'P008', 'P009'],
        'quantity_sold': [3, 1, 2],
        'price_per_unit': [14.99, 22.99, 11.99],
        'customer_name': ['Grace', 'Henry', 'Ivy'],
        'purchase_date': ['2022-01-07', '2022-01-08', '2022-01-09']
    }
    api_df = pd.DataFrame(api_data)
    return api_df

# Function for data consolidation
def data_consolidation(online_df, offline_df, api_df):
    # Merge data from web scraping, database query, and API integration
    merged_df = pd.concat([online_df, offline_df, api_df], ignore_index=True)
    return merged_df

# Main function
def main():
    # Call data collection functions
    online_data = web_scraping()
    offline_data = database_query()
    api_data = api_integration()
    
    # Consolidate data into a single dataset
    consolidated_data = data_consolidation(online_data, offline_data, api_data)
    
    # Display consolidated data
    print("Consolidated Data:")
    print(consolidated_data)

if __name__ == "__main__":
    main()
