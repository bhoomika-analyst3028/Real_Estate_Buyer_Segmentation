
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Project folder path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Load buyer-level dataset
buyer_data = pd.read_csv(
    os.path.join(BASE_DIR, "Analysis", "buyer_level_data.csv")
)

# Age distribution chart
plt.figure(figsize=(9, 5))

sns.histplot(
    buyer_data["age"],
    bins=20,
    kde=True
)

plt.title("Buyer Age Distribution")
plt.xlabel("Age")
plt.ylabel("Number of Buyers")

plt.tight_layout()

# Save chart
plt.savefig(
    os.path.join(BASE_DIR, "Analysis", "buyer_age_distribution.png"),
    dpi=300
)

plt.show()

# Buyer Gender Distribution
plt.figure(figsize=(7, 5))

sns.countplot(
    data=buyer_data,
    x="gender"
)

plt.title("Buyer Gender Distribution")
plt.xlabel("Gender")
plt.ylabel("Number of Buyers")

plt.tight_layout()

plt.savefig(
    os.path.join(BASE_DIR, "Analysis", "buyer_gender_distribution.png"),
    dpi=300
)

plt.show()

# Buyer Acquisition Purpose Distribution
plt.figure(figsize=(7, 5))

sns.countplot(
    data=buyer_data,
    x="acquisition_purpose"
)

plt.title("Buyer Acquisition Purpose Distribution")
plt.xlabel("Acquisition Purpose")
plt.ylabel("Number of Buyers")

plt.tight_layout()

plt.savefig(
    os.path.join(BASE_DIR, "Analysis", "buyer_acquisition_purpose.png"),
    dpi=300
)

plt.show()

# Buyer Loan Application Distribution
plt.figure(figsize=(7, 5))

sns.countplot(
    data=buyer_data,
    x="loan_applied"
)

plt.title("Buyer Loan Application Distribution")
plt.xlabel("Loan Applied")
plt.ylabel("Number of Buyers")

plt.tight_layout()

plt.savefig(
    os.path.join(BASE_DIR, "Analysis", "buyer_loan_distribution.png"),
    dpi=300
)

plt.show()

# Buyer Client Type Distribution
plt.figure(figsize=(7, 5))

sns.countplot(
    data=buyer_data,
    x="client_type"
)

plt.title("Buyer Client Type Distribution")
plt.xlabel("Client Type")
plt.ylabel("Number of Buyers")

plt.tight_layout()

plt.savefig(
    os.path.join(BASE_DIR, "Analysis", "buyer_client_type.png"),
    dpi=300
)

plt.show()

# Total Properties Purchased Distribution
plt.figure(figsize=(9, 5))

sns.countplot(
    data=buyer_data,
    x="total_properties"
)

plt.title("Total Properties Purchased by Buyers")
plt.xlabel("Number of Properties")
plt.ylabel("Number of Buyers")

plt.tight_layout()

plt.savefig(
    os.path.join(BASE_DIR, "Analysis", "total_properties_distribution.png"),
    dpi=300
)

plt.show()

# Buyer Satisfaction Score Distribution
plt.figure(figsize=(7, 5))

sns.countplot(
    data=buyer_data,
    x="satisfaction_score"
)

plt.title("Buyer Satisfaction Score Distribution")
plt.xlabel("Satisfaction Score")
plt.ylabel("Number of Buyers")

plt.tight_layout()

plt.savefig(
    os.path.join(BASE_DIR, "Analysis", "buyer_satisfaction_distribution.png"),
    dpi=300
)

plt.show()

# Total Purchase Value Distribution
plt.figure(figsize=(9, 5))

sns.histplot(
    data=buyer_data,
    x="total_purchase_value",
    bins=25,
    kde=True
)

plt.title("Distribution of Total Purchase Value")
plt.xlabel("Total Purchase Value ($)")
plt.ylabel("Number of Buyers")

plt.tight_layout()

plt.savefig(
    os.path.join(BASE_DIR, "Analysis", "purchase_value_distribution.png"),
    dpi=300
)

plt.show()

# Average Property Area Distribution
plt.figure(figsize=(9, 5))

sns.histplot(
    data=buyer_data,
    x="average_property_area",
    bins=25,
    kde=True
)

plt.title("Distribution of Average Property Area")
plt.xlabel("Average Property Area (sqft)")
plt.ylabel("Number of Buyers")

plt.tight_layout()

plt.savefig(
    os.path.join(BASE_DIR, "Analysis", "average_property_area_distribution.png"),
    dpi=300
)

plt.show()

# Acquisition Purpose vs Average Purchase Value
plt.figure(figsize=(8, 5))

sns.barplot(
    data=buyer_data,
    x="acquisition_purpose",
    y="total_purchase_value",
    estimator="mean",
    errorbar=None
)

plt.title("Average Purchase Value by Acquisition Purpose")
plt.xlabel("Acquisition Purpose")
plt.ylabel("Average Purchase Value ($)")

plt.tight_layout()

plt.savefig(
    os.path.join(BASE_DIR, "Analysis", "purpose_vs_purchase_value.png"),
    dpi=300
)

plt.show()

# Client Type vs Average Purchase Value
plt.figure(figsize=(8, 5))

sns.barplot(
    data=buyer_data,
    x="client_type",
    y="total_purchase_value",
    estimator="mean",
    errorbar=None
)

plt.title("Average Purchase Value by Client Type")
plt.xlabel("Client Type")
plt.ylabel("Average Purchase Value ($)")

plt.tight_layout()

plt.savefig(
    os.path.join(BASE_DIR, "Analysis", "client_type_vs_purchase_value.png"),
    dpi=300
)

plt.show()

# Loan Applied vs Average Purchase Value
plt.figure(figsize=(8, 5))

sns.barplot(
    data=buyer_data,
    x="loan_applied",
    y="total_purchase_value",
    estimator="mean",
    errorbar=None
)

plt.title("Average Purchase Value by Loan Application")
plt.xlabel("Loan Applied")
plt.ylabel("Average Purchase Value ($)")

plt.tight_layout()

plt.savefig(
    os.path.join(BASE_DIR, "Analysis", "loan_vs_purchase_value.png"),
    dpi=300
)

plt.show()

# Country-wise Buyer Distribution
plt.figure(figsize=(12, 6))

country_order = buyer_data["country"].value_counts().index

sns.countplot(
    data=buyer_data,
    y="country",
    order=country_order
)

plt.title("Country-wise Buyer Distribution")
plt.xlabel("Number of Buyers")
plt.ylabel("Country")

plt.tight_layout()

plt.savefig(
    os.path.join(BASE_DIR, "Analysis", "country_wise_buyers.png"),
    dpi=300
)

plt.show()

# Region-wise Buyer Distribution
plt.figure(figsize=(12, 7))

region_order = buyer_data["region"].value_counts().index

sns.countplot(
    data=buyer_data,
    y="region",
    order=region_order
)

plt.title("Region-wise Buyer Distribution")
plt.xlabel("Number of Buyers")
plt.ylabel("Region")

plt.tight_layout()

plt.savefig(
    os.path.join(BASE_DIR, "Analysis", "region_wise_buyers.png"),
    dpi=300
)

plt.show()

# Property Type Distribution
property_counts = pd.DataFrame({
    "Property Type": ["Apartment", "Office"],
    "Total Purchases": [
        buyer_data["apartment_count"].sum(),
        buyer_data["office_count"].sum()
    ]
})

plt.figure(figsize=(7, 5))

sns.barplot(
    data=property_counts,
    x="Property Type",
    y="Total Purchases",
    errorbar=None
)

plt.title("Property Type Distribution")
plt.xlabel("Property Type")
plt.ylabel("Total Purchases")

plt.tight_layout()

plt.savefig(
    os.path.join(BASE_DIR, "Analysis", "property_type_distribution.png"),
    dpi=300
)

plt.show()

# Correlation Heatmap
numeric_data = buyer_data.select_dtypes(include="number")

# Remove Buyer ID from correlation analysis
numeric_data = numeric_data.drop(columns=["client_id"], errors="ignore")

plt.figure(figsize=(12, 8))

sns.heatmap(
    numeric_data.corr(),
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)

plt.title("Buyer Data Correlation Heatmap")

plt.tight_layout()

plt.savefig(
    os.path.join(BASE_DIR, "Analysis", "correlation_heatmap.png"),
    dpi=300
)

plt.show()

# EDA Summary Report

print("\n========== EDA SUMMARY REPORT ==========")

print("\n1. Total Buyers:", buyer_data["client_id"].nunique())

print("\n2. Average Buyer Age:",
      round(buyer_data["age"].mean(), 2))

print("\n3. Average Satisfaction Score:",
      round(buyer_data["satisfaction_score"].mean(), 2))

print("\n4. Average Properties per Buyer:",
      round(buyer_data["total_properties"].mean(), 2))

print("\n5. Average Total Purchase Value:",
      round(buyer_data["total_purchase_value"].mean(), 2))

print("\n6. Most Common Acquisition Purpose:",
      buyer_data["acquisition_purpose"].mode()[0])

print("\n7. Most Common Client Type:",
      buyer_data["client_type"].mode()[0])

print("\n8. Most Common Country:",
      buyer_data["country"].mode()[0])

print("\n9. Most Common Region:",
      buyer_data["region"].mode()[0])

print("\n10. Most Common Referral Channel:",
      buyer_data["referral_channel"].mode()[0])

print("\n========================================")

