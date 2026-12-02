
import pandas as pd

# Load customer enquiry dataset
df = pd.read_csv("data/customer_enquiries.csv")

print("Dataset Shape:", df.shape)

print("\nFirst 5 Records:")
print(df.head())

print("\nService Category Distribution:")
print(df["service_category"].value_counts())

print("\nMissing Values:")
print(df.isnull().sum())
