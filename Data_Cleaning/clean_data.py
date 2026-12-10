
import pandas as pd
import os

# Project paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

clients_path = os.path.join(BASE_DIR, "Dataset", "clients.csv")
properties_path = os.path.join(BASE_DIR, "Dataset", "properties.csv")

# Load datasets
clients = pd.read_csv(clients_path)
properties = pd.read_csv(properties_path)

# Clean column names
clients.columns = clients.columns.str.strip()
properties.columns = properties.columns.str.strip()

# Remove duplicate rows
clients = clients.drop_duplicates()
properties = properties.drop_duplicates()

# Convert date of birth
clients["date_of_birth"] = pd.to_datetime(
    clients["date_of_birth"].astype(str).str.strip(),
    format="mixed",
    dayfirst=False,
    errors="coerce"
)

# Convert transaction date
properties["transaction_date"] = pd.to_datetime(
    properties["transaction_date"], format="%d-%m-%Y", errors="coerce"
)

# Clean sale price
properties["sale_price"] = (
    properties["sale_price"]
    .astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
)

properties["sale_price"] = pd.to_numeric(
    properties["sale_price"], errors="coerce"
)

# Check available and sold properties
# Missing client_ref for Available properties is intentional.

# Save cleaned datasets
output_dir = os.path.join(BASE_DIR, "Data_Cleaning")
os.makedirs(output_dir, exist_ok=True)

clients.to_csv(
    os.path.join(output_dir, "cleaned_clients.csv"), index=False
)

properties.to_csv(
    os.path.join(output_dir, "cleaned_properties.csv"), index=False
)

print("Data Cleaning Completed Successfully!")
print("Clients Shape:", clients.shape)
print("Properties Shape:", properties.shape)
print("Clients Missing Values:", clients.isnull().sum().sum())
print("Properties Missing Values:", properties.isnull().sum().sum())
print("Duplicate Clients:", clients.duplicated().sum())
print("Duplicate Properties:", properties.duplicated().sum())
