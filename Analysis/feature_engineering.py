
import pandas as pd
import os

# Project folder path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Load cleaned datasets
clients = pd.read_csv(
    os.path.join(BASE_DIR, "Data_Cleaning", "cleaned_clients.csv")
)

properties = pd.read_csv(
    os.path.join(BASE_DIR, "Data_Cleaning", "cleaned_properties.csv")
)

# Keep only sold properties
sold_properties = properties[
    properties["listing_status"] == "Sold"
].copy()

# Merge clients and sold properties
merged_data = pd.merge(
    clients,
    sold_properties,
    left_on="client_id",
    right_on="client_ref",
    how="inner"
)

# Display results
print("Clients Shape:", clients.shape)
print("Sold Properties Shape:", sold_properties.shape)
print("Merged Data Shape:", merged_data.shape)

print("\nMerged Dataset Sample:")
print(merged_data.head())

print("\nUnique Buyers:", merged_data["client_id"].nunique())
print("Total Property Transactions:", len(merged_data))

# Calculate buyer age
clients["date_of_birth"] = pd.to_datetime(clients["date_of_birth"])

reference_date = pd.Timestamp("2025-12-31")

clients["age"] = (
    (reference_date - clients["date_of_birth"]).dt.days / 365.25
).round().astype(int)

# Create buyer-level property features
buyer_properties = merged_data.groupby("client_id").agg(
    total_properties=("listing_id", "count"),
    total_purchase_value=("sale_price", "sum"),
    average_sale_price=("sale_price", "mean"),
    average_property_area=("floor_area_sqft", "mean"),
    total_property_area=("floor_area_sqft", "sum"),
    apartment_count=("unit_category", lambda x: (x == "Apartment").sum()),
    office_count=("unit_category", lambda x: (x == "Office").sum()),
    first_purchase_date=("transaction_date", "min"),
    last_purchase_date=("transaction_date", "max")
).reset_index()

# Add client information
client_features = clients[
    [
        "client_id",
        "client_type",
        "age",
        "gender",
        "country",
        "region",
        "acquisition_purpose",
        "satisfaction_score",
        "loan_applied",
        "referral_channel"
    ]
]

buyer_data = pd.merge(
    client_features,
    buyer_properties,
    on="client_id",
    how="inner"
)

# Save buyer-level dataset
output_path = os.path.join(BASE_DIR, "Analysis", "buyer_level_data.csv")
buyer_data.to_csv(output_path, index=False)

# Display results
print("\n--- BUYER LEVEL DATA ---")
print("Buyer Dataset Shape:", buyer_data.shape)
print("Unique Buyers:", buyer_data["client_id"].nunique())

print("\nBuyer Dataset Sample:")
print(buyer_data.head())

print("\nBuyer Level Data Saved Successfully!")
